from abc import ABC, abstractmethod
from datetime import datetime
from typing import Optional, List

# Entities
from src.code_assistant.domain.entities.account import Account
from src.code_assistant.domain.entities.exercise import Exercise
from src.code_assistant.domain.entities.exercise_solution import\
    ExerciseSolution
from src.code_assistant.domain.entities.exercise_status import\
    ExerciseStatus


class IExerciseSolutionRepository(ABC):
    @abstractmethod
    async def submit_exercise_solution(self, exercise_solution_content: str,
            exercise_status: ExerciseStatus, student: Account, exercise: Exercise,
            submitted_on: datetime
        ) -> ExerciseSolution:
        ...


    @abstractmethod
    async def find_one_exercise_solution_by_student_and_exercise(
            self, exercise_id: int, student_id: int
        ) -> ExerciseSolution:
        ...


    @abstractmethod
    async def find_one_exercise_solution_by_id(self, exercise_solution_id: int
        ) -> Optional[ExerciseSolution]:
        ...


    @abstractmethod
    async def find_all_exercise_solution(
            self,
            exercise_id: int,
            page: int,
            exercise_solutions_per_page: int,
            sort_id: str | None,
            sort_direction: str | None,
            filter_constraint: List[str] | None,
        ) -> tuple[List[ExerciseSolution], int]:
        ...


    @abstractmethod
    async def update_exercise_solution(
            self, exercise_solution: ExerciseSolution
        ) -> ExerciseSolution:
        ...
