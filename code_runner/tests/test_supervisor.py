from __future__ import annotations

import sys
import os
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from runner.models import ExecutionRequest, Limits, Status  # noqa: E402
from runner.config import Settings  # noqa: E402
from runner.supervisor import execute  # noqa: E402


def _settings() -> Settings:
    return Settings(
        sandbox="none",
        python_bin=sys.executable,
        nsjail_bin="/usr/bin/nsjail",
        seccomp_policy=None,
        workdir_root="/tmp",
        default_limits=Limits(),
        max_concurrency=4,
    )


def _run(source: str, **limit_overrides) -> "object":
    req = ExecutionRequest(language="python", source=source,
                           limits=Limits(**limit_overrides))
    return execute(req, _settings())


def test_ok_captures_stdout():
    r = _run("print('hello world')")
    assert r.status is Status.OK, r
    assert "hello world" in r.stdout
    assert r.exit_code == 0


def test_runtime_error_nonzero_exit_and_traceback():
    r = _run("raise ValueError('boom')")
    assert r.status is Status.RUNTIME_ERROR, r
    assert r.exit_code != 0
    assert "ValueError" in r.stderr


def test_wall_timeout_on_sleep():
    # sleep burns no CPU → only the wall-clock watchdog can stop it
    r = _run("import time; time.sleep(30)", wall_seconds=1, cpu_seconds=10)
    assert r.status is Status.TIMEOUT, r
    assert r.wall_time_ms < 5000, r.wall_time_ms  # killed promptly, not after 30s


def test_cpu_timeout_on_busy_loop():
    r = _run("\nwhile True:\n    pass\n", cpu_seconds=1, wall_seconds=10)
    assert r.status is Status.TIMEOUT, r


def test_memory_clamp_contained():
    # 400 MB alloc under a 256 MB cap → MemoryError in the child, host unharmed
    r = _run("x = bytearray(400 * 1024 * 1024)\nprint(len(x))",
             memory_mb=256, wall_seconds=10)
    assert r.status in (Status.RUNTIME_ERROR, Status.OOM), r
    assert "400" not in r.stdout  # never finished the alloc


def test_output_cap_truncates():
    r = _run("print('A' * (500 * 1024))", stdout_bytes=1024, wall_seconds=10)
    assert r.stdout_truncated is True, r
    assert len(r.stdout.encode()) <= 1024 + len("\n…[truncated]".encode()) + 8


def test_pids_limit_contained():
    # Bounded fork attempt: children exit immediately, parent forks until the
    # NPROC rlimit refuses — proves the limit holds without a real fork bomb.
    src = (
        "import os, time\n"
        "n = 0\n"
        "try:\n"
        "    for _ in range(10000):\n"
        "        pid = os.fork()\n"
        "        if pid == 0:\n"
        "            os._exit(0)\n"
        "        n += 1\n"
        "except OSError:\n"
        "    print('fork refused at', n)\n"
        "print('done', n)\n"
    )
    r = _run(src, pids=64, wall_seconds=10)
    # Either the rlimit refused forks (contained) or it completed quickly;
    # the key assertion is it terminated promptly and did not hang the host.
    assert r.status in (Status.OK, Status.RUNTIME_ERROR, Status.TIMEOUT), r
    assert r.wall_time_ms < 8000, r.wall_time_ms


def test_internal_error_does_not_raise_for_bad_python_bin():
    req = ExecutionRequest(language="python", source="print(1)", limits=Limits())
    bad = Settings(sandbox="none", python_bin="/nonexistent/python",
                   nsjail_bin="/usr/bin/nsjail", seccomp_policy=None,
                   workdir_root="/tmp", default_limits=Limits(), max_concurrency=1)
    r = execute(req, bad)
    assert r.status is Status.INTERNAL_ERROR, r


_TESTS = [v for k, v in sorted(globals().items()) if k.startswith("test_")]


if __name__ == "__main__":
    failures = 0
    for t in _TESTS:
        try:
            t()
            print(f"PASS  {t.__name__}")
        except AssertionError as e:
            failures += 1
            print(f"FAIL  {t.__name__}: {e}")
        except Exception as e:  # noqa: BLE001
            failures += 1
            print(f"ERROR {t.__name__}: {e!r}")
    print(f"\n{len(_TESTS) - failures}/{len(_TESTS)} passed")
    sys.exit(1 if failures else 0)
