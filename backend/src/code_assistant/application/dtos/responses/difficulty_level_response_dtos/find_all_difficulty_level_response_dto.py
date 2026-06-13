from typing import List

from src.code_assistant.domain.entities.difficulty_level import DifficultyLevel


class FindAllDifficultyLevelResponseDTO:
    def __init__(self, all_difficulty_levels: List[DifficultyLevel]):
        self._all_difficulty_levels = all_difficulty_levels
    
    
    @property
    def all_difficulty_levels(self) -> List[DifficultyLevel]:
        return self._all_difficulty_levels