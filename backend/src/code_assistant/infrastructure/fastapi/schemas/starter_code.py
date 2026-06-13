from __future__ import annotations

from src.code_assistant.infrastructure.fastapi.schemas.base import CamelModel


class StarterCodeResponse(CamelModel):
    code: str
    editable_lines: str | None = None
