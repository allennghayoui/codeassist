from abc import ABC, abstractmethod
from typing import Awaitable, Optional, List

from src.code_assistant.domain.entities.difficulty_level import DifficultyLevel


class IDifficultyLevelRepository(ABC):
    
    @abstractmethod
    async def find_all_difficulty_level(self) -> List[DifficultyLevel]:
        ...