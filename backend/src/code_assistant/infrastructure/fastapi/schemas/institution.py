from __future__ import annotations

from src.code_assistant.infrastructure.fastapi.schemas.base import CamelModel


class InstitutionResponse(CamelModel):
    institution_id: int
    name: str
