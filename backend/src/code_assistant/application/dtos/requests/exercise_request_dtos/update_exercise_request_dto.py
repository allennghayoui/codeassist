from typing import List

from src.code_assistant.domain.entities.programming_language import ProgrammingLanguage
from src.code_assistant.domain.entities.starter_code import StarterCode
from datetime import datetime


class UpdateExerciseRequestDTO:

    def __init__(self, institution_id: int, course_id: int, exercise_id: int,
            title: str, programming_language: ProgrammingLanguage, exercise_given: str, unit_tests: str,
            proposed_solution: str | None, created_at: datetime | None, deadline: datetime | None,
            max_grade: float, difficulty_level_id: int,
            programming_concepts: List[str], simulator_id: int | None = None,
            starter_code: StarterCode | None = None,
            exercise_prerequisites_ids: List[int] = [],
            lecture_prerequisites_ids: List[int] = []
        ):
        
        self._institution_id = institution_id
        self._course_id = course_id
        self._exercise_id = exercise_id
        self._title = title
        self._programming_language = programming_language
        self._exercise_given = exercise_given
        self._starter_code = starter_code
        self._unit_tests = unit_tests
        self._proposed_solution = proposed_solution
        self._max_grade = max_grade
        self._created_at = created_at
        self._deadline = deadline
        self._difficulty_level_id = difficulty_level_id
        self._programming_concepts = programming_concepts
        self._simulator_id = simulator_id
        self._exercise_prerequisites_ids = exercise_prerequisites_ids
        self._lecture_prerequisites_ids = lecture_prerequisites_ids
    
    
    @property
    def institution_id(self) -> int:
        return self._institution_id
    
    
    @property
    def course_id(self) -> int:
        return self._course_id
    
    
    @property
    def exercise_id(self) -> int:
        return self._exercise_id
    
    
    @property
    def title(self) -> str:
        return self._title

    
    @property
    def programming_language(self) -> ProgrammingLanguage:
        return self._programming_language
    
    
    @property
    def exercise_given(self) -> str:
        return self._exercise_given
    
    
    @property
    def max_grade(self) -> float:
        return self._max_grade
    
    
    @property
    def starter_code(self) -> StarterCode | None:
        return self._starter_code
    
    
    @property
    def unit_tests(self) -> str:
        return self._unit_tests
    
    
    @property
    def proposed_solution(self) -> str | None:
        return self._proposed_solution
    
    
    @property
    def created_at(self) -> datetime | None:
        return self._created_at
    
    
    @property
    def deadline(self) -> datetime | None:
        return self._deadline
    
    
    @property
    def simulator_id(self) -> int | None:
        return self._simulator_id
    
    
    @property
    def difficulty_level_id(self) -> int:
        return self._difficulty_level_id
    
    
    @property
    def programming_concepts(self) -> List[str]:
        return self._programming_concepts
    
    
    @property
    def exercise_prerequisites_ids(self) -> List[int]:
        return self._exercise_prerequisites_ids
    
    
    @property
    def lecture_prerequisites_ids(self) -> List[int]:
        return self._lecture_prerequisites_ids