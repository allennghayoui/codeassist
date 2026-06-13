from __future__ import annotations

import os
import shutil
import signal
import subprocess
import tempfile
import threading
import time
from pathlib import Path
from typing import Optional

from .models import ExecutionRequest, ExecutionResult, Status
from .config import Settings
from .sandbox import build_invocation, ENTRY

_READ_CHUNK = 65536


def _kill_group(proc: subprocess.Popen) -> None:
    try:
        os.killpg(os.getpgid(proc.pid), signal.SIGKILL)
    except (ProcessLookupError, PermissionError):
        try:
            proc.kill()
        except ProcessLookupError:
            pass


class _CappedReader(threading.Thread):

    def __init__(self, stream, cap: int):
        super().__init__(daemon=True)
        self._stream = stream
        self._cap = cap
        self.data = bytearray()
        self.truncated = False

    def run(self) -> None:
        try:
            while True:
                chunk = self._stream.read(_READ_CHUNK)
                if not chunk:
                    break
                room = self._cap - len(self.data)
                if room > 0:
                    self.data.extend(chunk[:room])
                    if len(chunk) > room:
                        self.truncated = True
                else:
                    self.truncated = True
        except (ValueError, OSError):
            pass
        finally:
            try:
                self._stream.close()
            except OSError:
                pass


def _decode(buf: bytearray, truncated: bool) -> str:
    text = buf.decode("utf-8", errors="replace")
    if truncated:
        text += "\n…[truncated]"
    return text


def _status_to_returncode(wait_status: int) -> Optional[int]:
    if os.WIFSIGNALED(wait_status):
        return -os.WTERMSIG(wait_status)
    if os.WIFEXITED(wait_status):
        return os.WEXITSTATUS(wait_status)
    return None


def execute(request: ExecutionRequest, settings: Settings) -> ExecutionResult:
    workdir = tempfile.mkdtemp(prefix="run_", dir=settings.workdir_root)
    try:
        (Path(workdir) / ENTRY).write_text(request.source, encoding="utf-8")
        argv, preexec = build_invocation(request, workdir, settings)

        start = time.monotonic()
        try:
            proc = subprocess.Popen(
                argv,
                cwd=workdir,
                stdin=subprocess.DEVNULL,
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                preexec_fn=preexec,
                # `none` sets the session in preexec (setsid); avoid doing it twice.
                start_new_session=(preexec is None),
                close_fds=True,
            )
        except (OSError, ValueError) as exc:
            return ExecutionResult(
                status=Status.INTERNAL_ERROR, stdout="",
                stderr=f"failed to start execution: {exc!r}", exit_code=None,
                wall_time_ms=0, cpu_time_ms=0, memory_peak_kb=0,
            )

        out_reader = _CappedReader(proc.stdout, request.limits.stdout_bytes)
        err_reader = _CappedReader(proc.stderr, request.limits.stderr_bytes)
        out_reader.start()
        err_reader.start()

        timed_out = threading.Event()
        watchdog = threading.Timer(
            request.limits.wall_seconds,
            lambda: (timed_out.set(), _kill_group(proc)),
        )
        watchdog.start()

        wait_status = 0
        rusage = None
        try:
            _, wait_status, rusage = os.wait4(proc.pid, 0)
        except ChildProcessError:
            pass
        finally:
            watchdog.cancel()

        # We reaped via wait4; stop Popen from trying to reap again.
        proc.returncode = _status_to_returncode(wait_status)

        _kill_group(proc)  # sweep any forked survivors still in the group
        out_reader.join(timeout=2)
        err_reader.join(timeout=2)

        wall_ms = int((time.monotonic() - start) * 1000)
        if rusage is not None:
            cpu_ms = int((rusage.ru_utime + rusage.ru_stime) * 1000)
            mem_peak_kb = int(rusage.ru_maxrss)  # Linux: kilobytes
        else:
            cpu_ms = 0
            mem_peak_kb = 0

        rc = proc.returncode
        status = _classify(rc, timed_out.is_set())

        return ExecutionResult(
            status=status,
            stdout=_decode(out_reader.data, out_reader.truncated),
            stderr=_decode(err_reader.data, err_reader.truncated),
            exit_code=rc,
            wall_time_ms=wall_ms,
            cpu_time_ms=max(cpu_ms, 0),
            memory_peak_kb=mem_peak_kb,
            stdout_truncated=out_reader.truncated,
            stderr_truncated=err_reader.truncated,
        )
    except Exception as exc:
        return ExecutionResult(
            status=Status.INTERNAL_ERROR, stdout="",
            stderr=f"supervisor error: {exc!r}", exit_code=None,
            wall_time_ms=0, cpu_time_ms=0, memory_peak_kb=0,
        )
    finally:
        shutil.rmtree(workdir, ignore_errors=True)


def _classify(returncode: Optional[int], timed_out: bool) -> Status:
    if timed_out:
        return Status.TIMEOUT
    if returncode is None:
        return Status.INTERNAL_ERROR
    if returncode < 0:
        sig = -returncode
        if sig == signal.SIGXCPU:
            return Status.TIMEOUT          # CPU-time limit
        if sig == signal.SIGKILL:
            return Status.OOM              # cgroup OOM-kill (best-effort in `none`)
        return Status.RUNTIME_ERROR        # other fatal signal (SIGSEGV, etc.)
    if returncode == 0:
        return Status.OK
    return Status.RUNTIME_ERROR            # non-zero exit (tracebacks, MemoryError, test fail)
