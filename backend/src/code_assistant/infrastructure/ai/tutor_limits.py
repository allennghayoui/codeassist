from __future__ import annotations

from typing import List

from pydantic_ai.settings import ModelSettings
from pydantic_ai.usage import UsageLimits

from src.code_assistant.application.interfaces.tutor_interface import TutorMessage


class TutorLimits:

    DEFAULT_MAX_HISTORY_TURNS = 10
    DEFAULT_OUTPUT_TOKENS_LIMIT = 700
    DEFAULT_REQUEST_LIMIT = 3
    DEFAULT_MAX_TOKENS = 700

    def __init__(self, max_history_turns: int | None = None,
            output_tokens_limit: int | None = None,
            request_limit: int | None = None,
            max_tokens: int | None = None
        ):

        self._max_history_turns = (
            max_history_turns if max_history_turns is not None
            else self.DEFAULT_MAX_HISTORY_TURNS
        )
        self._output_tokens_limit = (
            output_tokens_limit if output_tokens_limit is not None
            else self.DEFAULT_OUTPUT_TOKENS_LIMIT
        )
        self._request_limit = (
            request_limit if request_limit is not None
            else self.DEFAULT_REQUEST_LIMIT
        )
        self._max_tokens = (
            max_tokens if max_tokens is not None else self.DEFAULT_MAX_TOKENS
        )


    @property
    def max_history_turns(self) -> int:
        return self._max_history_turns


    def usage_limits(self) -> UsageLimits:
        return UsageLimits(
            request_limit=self._request_limit,
            output_tokens_limit=self._output_tokens_limit,
        )


    def model_settings(self) -> ModelSettings:
        return ModelSettings(max_tokens=self._max_tokens)


    def trim_history(self, history: List[TutorMessage]) -> List[TutorMessage]:
        if len(history) <= self._max_history_turns:
            return history
        return history[-self._max_history_turns:]
