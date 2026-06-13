from __future__ import annotations

from src.code_assistant.infrastructure.fastapi.schemas.base import CamelModel


class EducationLevelResponse(CamelModel):
    education_level_id: int
    name: str


class EducationLevelDeletedResponse(CamelModel):
    education_level_id: int
