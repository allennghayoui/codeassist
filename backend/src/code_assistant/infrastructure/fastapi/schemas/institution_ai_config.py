from __future__ import annotations

from src.code_assistant.infrastructure.fastapi.schemas.base import CamelModel


class InstitutionAIConfigResponse(CamelModel):
    provider: str
    model: str
    configured: bool


class InstitutionAIConfigStateResponse(CamelModel):
    configured: bool
    provider: str | None = None
    model: str | None = None
