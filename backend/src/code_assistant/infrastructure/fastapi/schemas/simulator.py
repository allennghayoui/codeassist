from __future__ import annotations

from typing import Any

from src.code_assistant.infrastructure.fastapi.schemas.base import CamelModel


class SimulatorResponse(CamelModel):
    simulator_id: int
    name: str | None = None
    app_code: str | None = None


class SimulatorDeletedResponse(CamelModel):
    simulator_id: int


class GenerateSimulatorCodeResponse(CamelModel):
    message: str
    updated_code: str | None = None


class SimulatorAIAvailabilityResponse(CamelModel):
    available: bool
