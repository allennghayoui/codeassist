from __future__ import annotations

from pydantic import Field, field_validator

from src.code_assistant.infrastructure.fastapi.schemas.base import CamelModel
from src.code_assistant.infrastructure.fastapi.schemas.exercise_feedback import \
    ProgrammingConceptFeedbackResponse


class ProgrammingConceptResponse(CamelModel):
    programming_concept_id: int | None = None
    name: str
    programming_concept_feedbacks: list[ProgrammingConceptFeedbackResponse] = Field(
        default_factory=list
    )

    @field_validator("programming_concept_feedbacks", mode="before")
    @classmethod
    def _none_to_empty(cls, value):
        return [] if value is None else value
