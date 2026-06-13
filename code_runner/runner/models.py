
from __future__ import annotations

from dataclasses import dataclass, field, asdict
from enum import Enum
from typing import Any, Dict


class Status(str, Enum):

    OK = "OK"                       # process exited 0
    RUNTIME_ERROR = "RUNTIME_ERROR"  # non-zero exit (incl. Python tracebacks, MemoryError)
    TIMEOUT = "TIMEOUT"             # wall-clock or CPU limit hit
    OOM = "OOM"                     # killed for exceeding the memory limit
    OUTPUT_LIMIT = "OUTPUT_LIMIT"   # stdout/stderr exceeded the byte cap
    INTERNAL_ERROR = "INTERNAL_ERROR"  # the supervisor itself failed


@dataclass(frozen=True)
class Limits:

    cpu_seconds: int = 5
    wall_seconds: int = 10        # prevents long time.sleep()
    memory_mb: int = 256
    pids: int = 64
    nofile: int = 64
    fsize_mb: int = 8
    stdout_bytes: int = 64 * 1024
    stderr_bytes: int = 64 * 1024

    @classmethod
    def from_dict(cls, data: Dict[str, Any] | None) -> "Limits":
        if not data:
            return cls()
        known = {f for f in cls.__dataclass_fields__}
        return cls(**{k: v for k, v in data.items() if k in known})


@dataclass(frozen=True)
class ExecutionRequest:
    language: str
    source: str
    limits: Limits = field(default_factory=Limits)

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "ExecutionRequest":
        return cls(
            language=data["language"],
            source=data["source"],
            limits=Limits.from_dict(data.get("limits")),
        )


@dataclass
class ExecutionResult:

    status: Status
    stdout: str
    stderr: str
    exit_code: int | None
    wall_time_ms: int
    cpu_time_ms: int
    memory_peak_kb: int
    stdout_truncated: bool = False
    stderr_truncated: bool = False

    def to_dict(self) -> Dict[str, Any]:
        data = asdict(self)
        data["status"] = self.status.value
        return data
