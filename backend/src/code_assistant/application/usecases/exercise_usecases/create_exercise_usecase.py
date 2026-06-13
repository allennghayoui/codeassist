from datetime import datetime, timezone

# Entities
from src.code_assistant.domain.entities.exercise import Exercise
from src.code_assistant.domain.entities.programming_concept import ProgrammingConcept
from src.code_assistant.domain.entities.programming_language import ProgrammingLanguage

# Interfaces
from src.code_assistant.application.interfaces.usecase_interface import IUsecase
from src.code_assistant.application.interfaces.repository_interfaces.\
    exercise_repository_interface import IExerciseRepository

# DTOs
from src.code_assistant.application.dtos.requests.exercise_request_dtos.\
    create_exercise_request_dto import CreateExerciseRequestDTO

# Exceptions
from src.code_assistant.domain.exceptions import UnsupportedProgrammingLanguage


class CreateExerciseUsecase(IUsecase[CreateExerciseRequestDTO, Exercise]):
    def __init__(self, exercise_repository: IExerciseRepository):
        self._exercise_repository = exercise_repository


    async def execute(self, usecase_request: CreateExerciseRequestDTO) -> Exercise:

        programming_concepts = frozenset(
            ProgrammingConcept(
                institution_id=usecase_request.institution_id,
                name=concept_name,
            )
            for concept_name in usecase_request.programming_concepts
        )

        if usecase_request.programming_language != ProgrammingLanguage.PYTHON.value:
            raise UnsupportedProgrammingLanguage(usecase_request.programming_language + " is not supported yet")

        exercise = Exercise(
            course_id=usecase_request.course_id,
            exercise_given=usecase_request.exercise_given,
            title=usecase_request.title,
            programming_language=usecase_request.programming_language,
            unit_tests=usecase_request.unit_tests,
            proposed_solution=usecase_request.proposed_solution,
            created_at=datetime.now(timezone.utc),
            deadline=usecase_request.deadline,
            max_grade=usecase_request.max_grade,
            starter_code=usecase_request.starter_code,
            difficulty_level_id=usecase_request.difficulty_level_id,
            simulator_id=usecase_request.simulator_id,
            programming_concepts=programming_concepts,
            exercise_prerequisites_ids=frozenset(
                usecase_request.exercise_prerequisites_ids
            ),
            lecture_prerequisites_ids=frozenset(
                usecase_request.lecture_prerequisites_ids
            ),
        )

        return await self._exercise_repository.create_exercise(exercise=exercise)
