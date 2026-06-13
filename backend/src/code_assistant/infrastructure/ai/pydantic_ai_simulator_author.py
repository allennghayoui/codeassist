from __future__ import annotations

import logging

from pydantic_ai import Agent
from pydantic_ai.models import Model
from pydantic_ai.usage import RunUsage

from src.code_assistant.application.interfaces.simulator_author_interface import (
    ISimulatorAuthor, SimulatorAuthorRequest, SimulatorAuthorResult,
    SimulatorAuthorMessage,
)
from src.code_assistant.infrastructure.ai.prompts.simulator_author_prompts import (
    SimulatorAuthorPrompts,
)


# Cap replayed conversation history sent to the model. The full client-side
# history is preserved on the frontend; this just bounds tokens per request.
_MAX_HISTORY_TURNS = 10


class PydanticAISimulatorAuthor(ISimulatorAuthor):

    def __init__(self, model: Model | str):
        self._agent: Agent[None, SimulatorAuthorResult] = Agent(
            model,
            output_type=SimulatorAuthorResult,
            system_prompt=SimulatorAuthorPrompts.SYSTEM,
        )
        self._logger = logging.getLogger("code_assistant.simulator_author")


    async def generate(
            self, request: SimulatorAuthorRequest
        ) -> SimulatorAuthorResult:
        usage = RunUsage()

        # Build a single user message that includes the bounded history + the
        # current code + the new instructor message.
        history = self._trim_history(request.history)
        prompt = self._compose_prompt(request, history)

        run = await self._agent.run(prompt, usage=usage)
        result = run.output

        self._log_call(
            outcome=("CODE_PROPOSED" if result.updated_code else "REPLY_ONLY"),
            history_turns=len(history), usage=usage,
        )
        return result


    @staticmethod
    def _trim_history(
            history: list[SimulatorAuthorMessage]
        ) -> list[SimulatorAuthorMessage]:
        if len(history) <= _MAX_HISTORY_TURNS:
            return history
        return history[-_MAX_HISTORY_TURNS:]


    @staticmethod
    def _compose_prompt(
            request: SimulatorAuthorRequest,
            history: list[SimulatorAuthorMessage]
        ) -> str:
        if not history:
            return SimulatorAuthorPrompts.build_user_prompt(request)

        transcript = "\n".join(
            f"{turn.role.upper()}: {turn.content}" for turn in history
        )
        return (
            "RECENT CONVERSATION (most recent last):\n"
            f"{transcript}\n\n"
            + SimulatorAuthorPrompts.build_user_prompt(request)
        )


    def _log_call(self, *, outcome: str, history_turns: int,
            usage: RunUsage
        ) -> None:
        self._logger.info(
            "simulator_author outcome=%s history=%d | usage(in=%s out=%s requests=%s)",
            outcome, history_turns,
            usage.input_tokens, usage.output_tokens, usage.requests,
        )
