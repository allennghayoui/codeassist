from abc import ABC, abstractmethod
from typing import List

from src.code_assistant.domain.entities.exercise_status import ExerciseStatus


class IExerciseStatusRepository(ABC):

    
    @abstractmethod
    async def find_all_exercise_status(self) -> List[ExerciseStatus]:
        ...