from __future__ import annotations

from abc import ABC, abstractmethod
from typing import List, Literal

from pydantic import BaseModel, Field


class TutorMessage(BaseModel):
    role: Literal["user", "assistant"]
    content: str


class HintRequest(BaseModel):
    exercise_given: str
    programming_concepts: List[str] = Field(default_factory=list)
    student_code: str
    student_query: str
    history: List[TutorMessage] = Field(default_factory=list)


class HintResult(BaseModel):
    outcome: Literal["ANSWERED", "REFUSED"]
    message: str
    suggested_concepts: List[str] = Field(default_factory=list)


class ITutor(ABC):
    @abstractmethod
    async def give_hint(self, request: HintRequest) -> HintResult:
        ...
