from __future__ import annotations

from datetime import date, datetime
from typing import Any

from pydantic import field_validator

from src.code_assistant.infrastructure.fastapi.schemas.base import CamelModel


def _enum_value(value: Any) -> Any:
    return value.value if hasattr(value, "value") else value


class ExerciseSolutionResponse(CamelModel):
    exercise_solution_id: int
    exercise_id: int
    student_id: int
    student_name: str
    submitted_on: datetime | date
    current_grade: float | None = None
    max_grade: float | None = None
    exercise_solution_content: str
    instructor_comments: str | None = None
    exercise_status: str
    attempt_number: int | None = None

    _status = field_validator("exercise_status", mode="before")(_enum_value)


class ExerciseSolutionSubmittedResponse(CamelModel):
    exercise_solution_id: int
    exercise_id: int
    student_id: int
    exercise_solution_content: str
    exercise_status: str

    _status = field_validator("exercise_status", mode="before")(_enum_value)


class ExerciseSolutionRunResponse(CamelModel):
    outcome: str
    summary: Any | None = None
    failures: Any | None = None
    stdout: str | None = None
    duration_ms: int | None = None


class ExerciseSolutionPageResponse(CamelModel):
    exercise_solutions: list[ExerciseSolutionResponse]
    page_numbers: list[int | None]
