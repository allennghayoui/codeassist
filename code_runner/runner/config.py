from __future__ import annotations

import os
import sys
import logging
from dataclasses import dataclass

from .models import Limits

logger = logging.getLogger("code_runner.config")


@dataclass(frozen=True)
class Settings:
    sandbox: str
    python_bin: str
    nsjail_bin: str
    seccomp_policy: str | None
    workdir_root: str
    default_limits: Limits
    max_concurrency: int

    @classmethod
    def from_env(cls) -> "Settings":
        sandbox = os.getenv("RUNNER_SANDBOX", "nsjail").strip().lower()
        if sandbox not in ("nsjail", "none"):
            raise ValueError(
                f"RUNNER_SANDBOX must be 'nsjail' or 'none', got {sandbox!r}"
            )

        if sandbox == "none":
            logger.warning(
                "RUNNER_SANDBOX=none — the supervisor provides ONLY rlimits, "
                "wall-clock timeout and output caps; it does NOT create "
                "namespaces or block the network by itself. Safe ONLY inside a "
                "locked-down container (no network, read-only rootfs, cap-drop "
                "ALL). Never run it on a bare host or a networked/privileged "
                "container."
            )

        return cls(
            sandbox=sandbox,
            # In the image this is the pinned python:3.12 interpreter.
            python_bin=os.getenv("RUNNER_PYTHON_BIN", sys.executable),
            nsjail_bin=os.getenv("RUNNER_NSJAIL_BIN", "/usr/bin/nsjail"),
            seccomp_policy=os.getenv("RUNNER_SECCOMP_POLICY") or None,
            workdir_root=os.getenv("RUNNER_WORKDIR_ROOT", "/tmp"),
            default_limits=Limits(),
            max_concurrency=int(os.getenv("RUNNER_MAX_CONCURRENCY", "4")),
        )
