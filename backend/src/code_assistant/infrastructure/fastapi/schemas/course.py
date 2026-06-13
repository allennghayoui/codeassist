from __future__ import annotations

from datetime import datetime

from pydantic import Field, field_validator

from src.code_assistant.infrastructure.fastapi.schemas.base import CamelModel
from src.code_assistant.infrastructure.fastapi.schemas.role import RoleResponse
from src.code_assistant.infrastructure.fastapi.schemas.education_level import \
    EducationLevelResponse


class CourseMemberResponse(CamelModel):
    account_id: int
    first_name: str
    last_name: str
    email: str
    role: RoleResponse | None = None
    education_level: EducationLevelResponse | None = None
    profile_biography: str | None = None
    profile_picture_uri: str | None = None


class CourseResponse(CamelModel):
    course_id: int
    title: str
    description: str
    created_at: datetime
    instructor: CourseMemberResponse
    students: list[CourseMemberResponse] = Field(default_factory=list)
    lectures: list[int] = Field(default_factory=list)
    exercises: list[int] = Field(default_factory=list)

    @field_validator("students", mode="before")
    @classmethod
    def _students_none_to_empty(cls, value):
        return [] if value is None else value

    @field_validator("lectures", mode="before")
    @classmethod
    def _lecture_ids(cls, value):
        if value is None:
            return []
        return [getattr(item, "lecture_id", item) for item in value]

    @field_validator("exercises", mode="before")
    @classmethod
    def _exercise_ids(cls, value):
        if value is None:
            return []
        return [getattr(item, "exercise_id", item) for item in value]


class CourseDeletedResponse(CamelModel):
    course_id: int


class CourseListResponse(CamelModel):
    courses: list[CourseResponse]


class CoursePageResponse(CamelModel):
    courses: list[CourseResponse]
    page_numbers: list[int | None]
