from __future__ import annotations

from abc import ABC, abstractmethod
from typing import List, Literal

from pydantic import BaseModel, Field


class SimulatorAuthorMessage(BaseModel):
    role: Literal["user", "assistant"]
    content: str


class SimulatorAuthorRequest(BaseModel):
    current_code: str
    instructor_message: str
    history: List[SimulatorAuthorMessage] = Field(default_factory=list)


class SimulatorAuthorResult(BaseModel):
    message: str
    updated_code: str | None = None


class ISimulatorAuthor(ABC):
    @abstractmethod
    async def generate(
            self, request: SimulatorAuthorRequest
        ) -> SimulatorAuthorResult:
        ...
