from __future__ import annotations

import os
import resource
from typing import Callable, List, Optional, Tuple

from .models import ExecutionRequest
from .config import Settings

ENTRY = "main.py"


def _rlimit_preexec(request: ExecutionRequest) -> Callable[[], None]:
    limits = request.limits

    def preexec() -> None:
        os.setsid()
        cpu = limits.cpu_seconds
        resource.setrlimit(resource.RLIMIT_CPU, (cpu, cpu + 1))
        mem = limits.memory_mb * 1024 * 1024
        resource.setrlimit(resource.RLIMIT_AS, (mem, mem))
        resource.setrlimit(resource.RLIMIT_NPROC, (limits.pids, limits.pids))
        resource.setrlimit(resource.RLIMIT_NOFILE, (limits.nofile, limits.nofile))
        fsize = limits.fsize_mb * 1024 * 1024
        resource.setrlimit(resource.RLIMIT_FSIZE, (fsize, fsize))
        resource.setrlimit(resource.RLIMIT_CORE, (0, 0))

    return preexec


def _interpreter_argv(settings: Settings) -> List[str]:
    return [settings.python_bin, "-I", "-B", ENTRY]


def _nsjail_argv(request: ExecutionRequest, workdir: str,
        settings: Settings) -> List[str]:
    limits = request.limits
    args = [
        settings.nsjail_bin,
        "--quiet",
        "--mode", "o",                 # execute once and exit
        "--hostname", "runner",
        "--cwd", "/sandbox",
        "--user", "99999", "--group", "99999",
        "--time_limit", str(limits.wall_seconds),
        "--max_cpus", "1",
        "--rlimit_as", str(limits.memory_mb),
        "--rlimit_cpu", str(limits.cpu_seconds),
        "--rlimit_nofile", str(limits.nofile),
        "--rlimit_fsize", str(limits.fsize_mb),
        # read-only system + a writable tmpfs scratch bound at /sandbox
        "--bindmount_ro", "/usr",
        "--bindmount_ro", "/bin",
        "--bindmount_ro", "/lib",
        "--bindmount_ro", "/lib64",
        "--bindmount", f"{workdir}:/sandbox",
        "--tmpfsmount", "/tmp",
        # nsjail clones a fresh net namespace by default → no interfaces, no network
    ]
    if settings.seccomp_policy:
        args += ["--seccomp_policy", settings.seccomp_policy]
    args += ["--"]
    return args


def build_invocation(request: ExecutionRequest, workdir: str,
        settings: Settings) -> Tuple[List[str], Optional[Callable[[], None]]]:
    """Return (argv, preexec_fn). preexec_fn is None for nsjail (it applies its
    own limits); the supervisor always starts a new session for group-kill."""
    interpreter = _interpreter_argv(settings)
    if settings.sandbox == "none":
        return interpreter, _rlimit_preexec(request)
    return _nsjail_argv(request, workdir, settings) + interpreter, None
