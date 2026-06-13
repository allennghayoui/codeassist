from typing import List

from src.code_assistant.domain.entities.exercise import Exercise


class FindAllExerciseResponseDTO:
    
    def __init__(self, all_exercises: List[Exercise]):
        self._all_exercises = all_exercises
    
    
    @property
    def all_exercises(self) -> List[Exercise]:
        return self._all_exercises