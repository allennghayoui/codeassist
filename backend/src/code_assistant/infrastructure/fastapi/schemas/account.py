from __future__ import annotations

from datetime import date, datetime
from typing import Any

from pydantic import Field, field_validator

from src.code_assistant.infrastructure.fastapi.schemas.base import CamelModel
from src.code_assistant.infrastructure.fastapi.schemas.institution import \
    InstitutionResponse
from src.code_assistant.infrastructure.fastapi.schemas.education_level import \
    EducationLevelResponse
from src.code_assistant.infrastructure.fastapi.schemas.role import RoleResponse
from src.code_assistant.infrastructure.fastapi.schemas.exercise_solution import \
    ExerciseSolutionResponse
from src.code_assistant.infrastructure.fastapi.schemas.chatbot_conversation import \
    ChatbotConversationResponse


class AccountResponse(CamelModel):
    account_id: int
    first_name: str
    last_name: str
    date_of_birth: date
    email: str
    profile_picture_uri: str | None = None
    profile_biography: str | None = None
    created_at: datetime
    institution: InstitutionResponse
    education_level: EducationLevelResponse
    role: RoleResponse
    password_reset_required: bool | None = None
    instructor_courses: list[Any] = Field(default_factory=list)
    student_courses: list[Any] = Field(default_factory=list)
    exercise_solutions: list[ExerciseSolutionResponse] = Field(default_factory=list)
    chatbot_conversations: list[ChatbotConversationResponse] = Field(
        default_factory=list
    )

    @field_validator(
        "instructor_courses", "student_courses",
        "exercise_solutions", "chatbot_conversations",
        mode="before",
    )
    @classmethod
    def _none_to_empty(cls, value):
        return [] if value is None else value


class AccountDeletedResponse(CamelModel):
    account_id: int


class AccountPageResponse(CamelModel):
    accounts: list[AccountResponse]
    page_numbers: list[int | None]
