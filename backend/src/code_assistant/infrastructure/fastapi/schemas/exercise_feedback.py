from __future__ import annotations

from pydantic import Field

from src.code_assistant.infrastructure.fastapi.schemas.base import CamelModel


class ProgrammingConceptFeedbackResponse(CamelModel):
    programming_concept_id: int
    exercise_feedback_id: int
    difficulty: int
    max_difficulty: int = Field(alias="max_difficulty")   # preserve snake_case wire key


class ExerciseFeedbackSubmittedResponse(CamelModel):
    exercise_feedback_id: int
    exercise_feedback_comment: str
    programming_concept_feedbacks: list[ProgrammingConceptFeedbackResponse]


class ProgrammingConceptDifficultyAverageResponse(CamelModel):
    programming_concept_name: str
    difficulty_average: float
    max_difficulty: int


class ExerciseFeedbackSummaryResponse(CamelModel):
    programming_concept_difficulty_averages: list[
        ProgrammingConceptDifficultyAverageResponse
    ]
