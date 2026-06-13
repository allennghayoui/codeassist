##########################################################
##########################################################
##########################################################
##########################################################
############# NO LONGER USED IN THIS PROJECT #############
##########################################################
##########################################################
##########################################################
##########################################################
from typing import Any, Dict, Optional
from dataclasses import dataclass
from dotenv import load_dotenv
import asyncio
import os
import requests

from src.code_assistant.application.interfaces.code_runner_interface import \
    ICodeRunner


@dataclass
class Judge0CodeRunner(ICodeRunner):

    def __init__(self):
        load_dotenv()


    async def run_code(self, code: str) -> Dict[str, Any]:

        create_submission_response = await self._create_submission(code)
        submission = await self._get_submission(
            create_submission_response["token"]
        )

        return {
            "status": self._map_status(submission.get("status")),
            "exit_code": submission.get("exit_code"),
            "stdout": submission.get("stdout") or "",
            "stderr": submission.get("stderr") or "",
            "wall_time_ms": int(float(submission.get("time") or 0) * 1000),
        }


    @staticmethod
    def _map_status(status: Optional[Dict[str, Any]]) -> str:
        # Judge0 status ids: 3=Accepted, 5=Time Limit Exceeded, others=error.
        status_id = (status or {}).get("id")
        if status_id == 3:
            return "OK"
        if status_id == 5:
            return "TIMEOUT"
        return "RUNTIME_ERROR"


    async def _create_submission(self, code: str) -> Dict[str, Any]:

        url = "https://judge0-ce.p.rapidapi.com/submissions"

        querystring = {"base64_encoded":"false","fields":"*"}

        python_language_id = 92

        data = {
            "language_id": python_language_id,
            "source_code": code
        }

        headers = {
            "content-type": "application/json",
            "Content-Type": "application/json",
            "X-RapidAPI-Key": os.getenv("JUDGE0_API_KEY"),
            "X-RapidAPI-Host": "judge0-ce.p.rapidapi.com"
        }

        # `requests` is synchronous — run it off the event loop instead of
        # `await`-ing it (the previous `await requests.post(...)` raised TypeError).
        response = await asyncio.to_thread(
            requests.post, url, json=data, headers=headers, params=querystring
        )

        return response.json()


    async def _get_submission(self, token: str) -> Dict[str, Any]:

        url = f"https://judge0-ce.p.rapidapi.com/submissions/{token}"

        querystring = {"base64_encoded":"false","fields":"*"}

        headers = {
            "X-RapidAPI-Key": os.getenv("JUDGE0_API_KEY"),
            "X-RapidAPI-Host": "judge0-ce.p.rapidapi.com"
        }

        response = await asyncio.to_thread(
            requests.get, url, headers=headers, params=querystring
        )

        return response.json()
