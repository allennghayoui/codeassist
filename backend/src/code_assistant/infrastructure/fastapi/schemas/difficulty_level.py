from __future__ import annotations

from src.code_assistant.infrastructure.fastapi.schemas.base import CamelModel


class DifficultyLevelResponse(CamelModel):
    difficulty_level_id: int
    name: str | None = None
