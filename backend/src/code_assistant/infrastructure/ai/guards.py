from __future__ import annotations

from pydantic import BaseModel, Field
from pydantic_ai import Agent
from pydantic_ai.models import Model

from src.code_assistant.infrastructure.ai.prompts.guard_prompts import GuardPrompts


class GuardDecision(BaseModel):
    on_topic: bool = Field(
        description="True if the message concerns the given programming "
        "exercise or programming in general; False if unrelated."
    )

    requests_solution: bool = Field(
        description="True if the student asks for the complete solution or full "
        "code rather than a hint or guidance; False otherwise."
    )

    reason: str = Field(
    )


class OutputGuardDecision(BaseModel):
    reveals_solution: bool = Field(
        description="True if the tutor's drafted reply hands over the complete "
        "solution or full working code the student could submit as-is; False if "
        "it only gives hints, conceptual guidance, or small illustrative fragments."
    )

    reason: str = Field(
        description="One short sentence explaining the classification."
    )


class GuardAgents:

   @staticmethod
   def build_input(model: Model | str) -> Agent[None, GuardDecision]:
       return Agent(
           model,
           output_type=GuardDecision,
           system_prompt=GuardPrompts.INPUT_SYSTEM,
       )

   @staticmethod
   def build_output(model: Model | str) -> Agent[None, OutputGuardDecision]:
       return Agent(
           model,
           output_type=OutputGuardDecision,
           system_prompt=GuardPrompts.OUTPUT_SYSTEM,
       )

