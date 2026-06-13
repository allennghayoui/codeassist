from __future__ import annotations

from pydantic_ai import Agent
from pydantic_ai.models import Model

from src.code_assistant.application.interfaces.tutor_interface import HintResult
from src.code_assistant.infrastructure.ai.prompts.hint_prompts import HintPrompts


class HintGenerator:

    @staticmethod
    def build(model: Model | str) -> Agent[None, HintResult]:
        return Agent(
            model,
            output_type=HintResult,
            system_prompt=HintPrompts.SYSTEM,
        )