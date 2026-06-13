from datetime import datetime
from typing import List, FrozenSet

from src.code_assistant.domain.entities.programming_language import ProgrammingLanguage
from src.code_assistant.domain.entities.lecture import Lecture
from src.code_assistant.domain.entities.exercise_solution import \
    ExerciseSolution
from src.code_assistant.domain.entities.difficulty_level import DifficultyLevel
from src.code_assistant.domain.entities.starter_code import StarterCode
from src.code_assistant.domain.entities.simulator import Simulator
from src.code_assistant.domain.entities.programming_concept import \
    ProgrammingConcept
from src.code_assistant.domain.entities.exercise_feedback import ExerciseFeedback


class Exercise:

    def __init__(self,
            course_id: int,
            title: str,
            programming_language: ProgrammingLanguage,
            exercise_given: str,
            unit_tests: str,
            created_at: datetime,
            max_grade: float,
            difficulty_level_id: int,
            exercise_id: int | None = None,
            proposed_solution: str | None = None,
            deadline: datetime | None = None,
            starter_code: StarterCode | None = None,
            simulator_id: int | None = None,
            programming_concepts: FrozenSet[ProgrammingConcept] | None = None,
            exercise_prerequisites_ids: FrozenSet[int] | None = None,
            lecture_prerequisites_ids: FrozenSet[int] | None = None,
            difficulty_level: DifficultyLevel | None = None,
            simulator: Simulator | None = None,
            exercise_solutions: List[ExerciseSolution] | None = None,
            exercise_feedbacks: List[ExerciseFeedback] | None = None,
            exercise_prerequisites: FrozenSet['Exercise'] | None = None,
            lecture_prerequisites: FrozenSet[Lecture] | None = None
        ):

        self._exercise_id = exercise_id
        self._course_id = course_id
        self._title = title
        self._programming_language = programming_language
        self._difficulty_level_id = difficulty_level_id
        self._max_grade = max_grade
        self._exercise_given = exercise_given
        self._starter_code = starter_code
        self._unit_tests = unit_tests
        self._proposed_solution = proposed_solution
        self._created_at = created_at
        self._deadline = deadline
        self._simulator_id = simulator_id
        self._programming_concepts = programming_concepts or frozenset()
        self._exercise_prerequisites_ids = exercise_prerequisites_ids or frozenset()
        self._lecture_prerequisites_ids = lecture_prerequisites_ids or frozenset()
        self._difficulty_level = difficulty_level
        self._simulator = simulator
        self._exercise_feedbacks = exercise_feedbacks or []
        self._exercise_prerequisites = exercise_prerequisites or frozenset()
        self._lecture_prerequisites = lecture_prerequisites or frozenset()
        self._exercise_solutions = exercise_solutions or []


    @property
    def exercise_id(self) -> int | None:
        return self._exercise_id


    @property
    def course_id(self) -> int:
        return self._course_id


    @property
    def title(self) -> str:
        return self._title
    @title.setter
    def title(self, new_title: str):
        self._title = new_title


    @property
    def programming_language(self) -> ProgrammingLanguage:
        return self._programming_language
    @programming_language.setter
    def programming_language(self, new_programming_language: ProgrammingLanguage):
        self._programming_language = new_programming_language


    @property
    def exercise_given(self) -> str:
        return self._exercise_given
    @exercise_given.setter
    def exercise_given(self, new_exercise_given: str):
        self._exercise_given = new_exercise_given


    @property
    def starter_code(self) -> StarterCode | None:
        return self._starter_code
    @starter_code.setter
    def starter_code(self, new_starter_code: StarterCode | None):
        self._starter_code = new_starter_code


    @property
    def unit_tests(self) -> str:
        return self._unit_tests
    @unit_tests.setter
    def unit_tests(self, new_unit_tests: str):
        self._unit_tests = new_unit_tests


    @property
    def proposed_solution(self) -> str | None:
        return self._proposed_solution
    @proposed_solution.setter
    def proposed_solution(self, new_proposed_solution: str | None):
        self._proposed_solution = new_proposed_solution


    @property
    def created_at(self) -> datetime:
        return self._created_at
    @created_at.setter
    def created_at(self, new_created_at: datetime):
        self._created_at = new_created_at


    @property
    def deadline(self) -> datetime | None:
        return self._deadline
    @deadline.setter
    def deadline(self, new_deadline: datetime | None):
        self._deadline = new_deadline


    @property
    def simulator_id(self) -> int | None:
        return self._simulator_id
    @simulator_id.setter
    def simulator_id(self, new_simulator_id: int | None):
        self._simulator_id = new_simulator_id


    @property
    def simulator(self) -> Simulator | None:
        return self._simulator


    @property
    def difficulty_level_id(self) -> int:
        return self._difficulty_level_id
    @difficulty_level_id.setter
    def difficulty_level_id(self, new_difficulty_level_id: int):
        self._difficulty_level_id = new_difficulty_level_id


    @property
    def difficulty_level(self) -> DifficultyLevel | None:
        return self._difficulty_level


    @property
    def max_grade(self) -> float:
        return self._max_grade
    @max_grade.setter
    def max_grade(self, new_max_grade: float):
        self._max_grade = new_max_grade


    @property
    def exercise_solutions(self) -> List[ExerciseSolution]:
        return self._exercise_solutions
    @exercise_solutions.setter
    def exercise_solutions(self,
            new_exercise_solutions: List[ExerciseSolution]
        ):
        self._exercise_solutions = new_exercise_solutions or []


    @property
    def exercise_feedbacks(self) -> List[ExerciseFeedback]:
        return self._exercise_feedbacks
    @exercise_feedbacks.setter
    def exercise_feedbacks(self,
            new_exercise_feedbacks: List[ExerciseFeedback]
        ):
        self._exercise_feedbacks = new_exercise_feedbacks or []


    @property
    def programming_concepts(self) -> FrozenSet[ProgrammingConcept]:
        return self._programming_concepts
    @programming_concepts.setter
    def programming_concepts(self,
            new_programming_concepts: FrozenSet[ProgrammingConcept]
        ):
        self._programming_concepts = new_programming_concepts or frozenset()


    @property
    def exercise_prerequisites_ids(self) -> FrozenSet[int]:
        return self._exercise_prerequisites_ids
    @exercise_prerequisites_ids.setter
    def exercise_prerequisites_ids(self,
            new_exercise_prerequisites_ids: FrozenSet[int]
        ):
        self._exercise_prerequisites_ids = \
            new_exercise_prerequisites_ids or frozenset()


    @property
    def lecture_prerequisites_ids(self) -> FrozenSet[int]:
        return self._lecture_prerequisites_ids
    @lecture_prerequisites_ids.setter
    def lecture_prerequisites_ids(self,
            new_lecture_prerequisites_ids: FrozenSet[int]
        ):
        self._lecture_prerequisites_ids = \
            new_lecture_prerequisites_ids or frozenset()


    @property
    def exercise_prerequisites(self) -> FrozenSet['Exercise']:
        return self._exercise_prerequisites


    @property
    def lecture_prerequisites(self) -> FrozenSet[Lecture]:
        return self._lecture_prerequisites
