from __future__ import annotations

from datetime import datetime

from pydantic import Field, field_validator

from src.code_assistant.infrastructure.fastapi.schemas.base import CamelModel
from src.code_assistant.infrastructure.fastapi.schemas.starter_code import \
    StarterCodeResponse
from src.code_assistant.infrastructure.fastapi.schemas.difficulty_level import \
    DifficultyLevelResponse
from src.code_assistant.infrastructure.fastapi.schemas.simulator import \
    SimulatorResponse
from src.code_assistant.infrastructure.fastapi.schemas.programming_concept import \
    ProgrammingConceptResponse
from src.code_assistant.infrastructure.fastapi.schemas.exercise_solution import \
    ExerciseSolutionResponse
from src.code_assistant.infrastructure.fastapi.schemas.exercise_feedback import \
    ProgrammingConceptFeedbackResponse
from src.code_assistant.infrastructure.fastapi.schemas.lecture import \
    LectureResponse

from src.code_assistant.domain.entities.programming_language import ProgrammingLanguage


class ExerciseFeedbackNestedResponse(CamelModel):
    exercise_feedback_id: int
    exercise_feedback_comment: str = Field(
        validation_alias="exercise_feedback_comment",
        serialization_alias="feedbackComment",
    )
    programming_concept_feedbacks: list[ProgrammingConceptFeedbackResponse] = Field(
        default_factory=list
    )

    @field_validator("programming_concept_feedbacks", mode="before")
    @classmethod
    def _none_to_empty(cls, value):
        return [] if value is None else value


class ExerciseResponse(CamelModel):
    exercise_id: int
    course_id: int | None = None
    title: str | None = None
    programming_language: ProgrammingLanguage
    exercise_given: str | None = None
    starter_code: StarterCodeResponse | None = None
    unit_tests: str | None = None
    proposed_solution: str | None = None
    created_at: datetime | None = None
    deadline: datetime | None = None
    max_grade: float | None = None
    exercise_solutions: list[ExerciseSolutionResponse] = Field(default_factory=list)
    difficulty_level: DifficultyLevelResponse | None = None
    simulator: SimulatorResponse | None = None
    programming_concepts: list[ProgrammingConceptResponse] = Field(default_factory=list)
    exercise_feedbacks: list[ExerciseFeedbackNestedResponse] = Field(
        default_factory=list
    )
    exercise_prerequisites: list["ExerciseResponse"] = Field(default_factory=list)
    lecture_prerequisites: list[LectureResponse] = Field(default_factory=list)

    @field_validator(
        "exercise_solutions", "programming_concepts", "exercise_feedbacks",
        "exercise_prerequisites", "lecture_prerequisites", mode="before",
    )
    @classmethod
    def _iterable_to_list(cls, value):
        # entity uses frozenset/None for some of these; normalise to a list
        return [] if value is None else list(value)


class ExerciseDeletedResponse(CamelModel):
    exercise_id: int
