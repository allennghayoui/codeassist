from __future__ import annotations

import asyncio
import logging
import os
from typing import Any, Dict, Optional

from fastapi import FastAPI, Header, HTTPException
from pydantic import BaseModel, Field

from .config import Settings
from .models import ExecutionRequest, Limits
from .supervisor import execute

logging.basicConfig(level=os.getenv("RUNNER_LOG_LEVEL", "INFO"))
logger = logging.getLogger("code_runner.api")

# Hard ceilings — the most a caller may ever request (design §2.2 + defence).
MAX_SOURCE_BYTES = 256 * 1024
_CEIL = Limits(
    cpu_seconds=15, wall_seconds=30, memory_mb=512, pids=128, nofile=256,
    fsize_mb=16, stdout_bytes=256 * 1024, stderr_bytes=256 * 1024,
)

settings = Settings.from_env()
_semaphore = asyncio.Semaphore(settings.max_concurrency)

app = FastAPI(
    title="code-runner",
    version="1",
    docs_url=None, redoc_url=None, openapi_url=None,  # internal service, no public schema
)


class ExecuteBody(BaseModel):
    language: str = Field(min_length=1, max_length=32)
    source: str
    limits: Optional[Dict[str, Any]] = None


def _require_token(provided: Optional[str]) -> None:
    expected = os.getenv("RUNNER_API_TOKEN")
    if expected and provided != expected:
        raise HTTPException(status_code=401, detail="invalid runner token")


def _clamp(requested: Limits) -> Limits:
    return Limits(
        cpu_seconds=min(requested.cpu_seconds, _CEIL.cpu_seconds),
        wall_seconds=min(requested.wall_seconds, _CEIL.wall_seconds),
        memory_mb=min(requested.memory_mb, _CEIL.memory_mb),
        pids=min(requested.pids, _CEIL.pids),
        nofile=min(requested.nofile, _CEIL.nofile),
        fsize_mb=min(requested.fsize_mb, _CEIL.fsize_mb),
        stdout_bytes=min(requested.stdout_bytes, _CEIL.stdout_bytes),
        stderr_bytes=min(requested.stderr_bytes, _CEIL.stderr_bytes),
    )


@app.get("/health")
async def health() -> Dict[str, Any]:
    return {
        "status": "ok",
        "sandbox": settings.sandbox,
        "max_concurrency": settings.max_concurrency,
    }


@app.post("/execute")
async def execute_endpoint(
    body: ExecuteBody,
    x_runner_token: Optional[str] = Header(default=None),
) -> Dict[str, Any]:
    _require_token(x_runner_token)

    if body.language.lower() != "python":
        raise HTTPException(
            status_code=400, detail=f"language not supported yet: {body.language}"
        )
    if len(body.source.encode("utf-8")) > MAX_SOURCE_BYTES:
        raise HTTPException(status_code=413, detail="source too large")

    request = ExecutionRequest(
        language="python",
        source=body.source,
        limits=_clamp(Limits.from_dict(body.limits)),
    )

    async with _semaphore:
        result = await asyncio.to_thread(execute, request, settings)

    logger.info(
        "exec status=%s wall_ms=%d cpu_ms=%d mem_kb=%d",
        result.status.value, result.wall_time_ms, result.cpu_time_ms,
        result.memory_peak_kb,
    )
    return result.to_dict()
