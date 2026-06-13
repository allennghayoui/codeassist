from abc import ABC, abstractmethod
from typing import List

from src.code_assistant.domain.entities.exercise import Exercise


class IExerciseRepository(ABC):
   
    @abstractmethod
    async def create_exercise(self, exercise: Exercise) -> Exercise:
        ...
    
    
    @abstractmethod
    async def find_one_exercise(self, exercise_id: int) -> Exercise | None:
        ...
    
    
    @abstractmethod
    async def find_all_exercises(self, target_course_id: int
        ) -> List[Exercise]:
        ...
    
    
    @abstractmethod
    async def update_exercise(self, exercise: Exercise) -> Exercise:
        ...
    
    
    @abstractmethod
    async def delete_exercise(self, exercise_id: int) -> int | None:
        ...