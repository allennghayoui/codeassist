from __future__ import annotations

import os
import asyncio
from typing import Any, Dict

import requests

from src.code_assistant.application.interfaces.code_runner_interface import \
    ICodeRunner


class SandboxCodeRunner(ICodeRunner):
    def __init__(self) -> None:
        self._base_url = os.getenv("RUNNER_URL", "http://runner:8000").rstrip("/")
        self._token = os.getenv("RUNNER_API_TOKEN")
        # Slightly above the runner's own wall-clock ceiling so the HTTP call
        # outlives a legitimately slow (but bounded) execution.
        self._timeout = float(os.getenv("RUNNER_HTTP_TIMEOUT", "35"))

    async def run_code(self, code: str, language: str = "python") -> Dict[str, Any]:
        try:
            return await asyncio.to_thread(self._post_execute, code, language)
        except requests.RequestException as error:
            # Transport failure (runner down/unreachable): surface as an internal
            # error the verdict parser maps to outcome ERROR (not a test failure).
            return {
                "status": "INTERNAL_ERROR",
                "exit_code": None,
                "stdout": "",
                "stderr": f"code runner unavailable: {error}",
                "wall_time_ms": 0,
            }

    def _post_execute(self, code: str, language: str) -> Dict[str, Any]:
        headers = {"Content-Type": "application/json"}
        if self._token:
            headers["X-Runner-Token"] = self._token

        response = requests.post(
            f"{self._base_url}/execute",
        json={"language": language, "source": code},
            headers=headers,
            timeout=self._timeout,
        )
        response.raise_for_status()
        return response.json()
