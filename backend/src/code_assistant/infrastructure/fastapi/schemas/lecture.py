from __future__ import annotations

from src.code_assistant.infrastructure.fastapi.schemas.base import CamelModel


class LectureResponse(CamelModel):
    lecture_id: int
    name: str | None = None
    lecture_slides_uri: str | None = None


class LectureDeletedResponse(CamelModel):
    lecture_id: int
