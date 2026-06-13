# Entities
from src.code_assistant.domain.entities.exercise import Exercise
from src.code_assistant.domain.entities.programming_concept import ProgrammingConcept

# Interfaces
from src.code_assistant.application.interfaces.usecase_interface import IUsecase
from src.code_assistant.application.interfaces.repository_interfaces.\
    exercise_repository_interface import IExerciseRepository

# DTOs
from src.code_assistant.application.dtos.requests.exercise_request_dtos.\
    update_exercise_request_dto import UpdateExerciseRequestDTO

# Exceptions
from src.code_assistant.domain.exceptions import (
    MissingInformation, NoRecordFound
)


class UpdateExerciseUsecase(IUsecase[UpdateExerciseRequestDTO, Exercise]):

    def __init__(self, exercise_repository: IExerciseRepository):
        self._exercise_repository = exercise_repository


    async def execute(self, usecase_request: UpdateExerciseRequestDTO) -> Exercise:

        if not usecase_request:
            raise MissingInformation(
                "Required information to update an exercise is missing"
            )

        exercise = await self._exercise_repository.find_one_exercise(
            exercise_id=usecase_request.exercise_id
        )

        if exercise is None:
            raise NoRecordFound(f"Exercise {usecase_request.exercise_id} not found")

        programming_concepts = frozenset(
            ProgrammingConcept(
                institution_id=usecase_request.institution_id,
                name=concept_name,
            )
            for concept_name in usecase_request.programming_concepts
        )

        exercise.simulator_id = usecase_request.simulator_id
        exercise.title = usecase_request.title
        exercise.programming_language = usecase_request.programming_language
        exercise.exercise_given = usecase_request.exercise_given
        exercise.starter_code = usecase_request.starter_code
        exercise.unit_tests = usecase_request.unit_tests
        exercise.proposed_solution = usecase_request.proposed_solution
        exercise.deadline = usecase_request.deadline
        exercise.difficulty_level_id = usecase_request.difficulty_level_id
        exercise.max_grade = usecase_request.max_grade
        exercise.programming_concepts = programming_concepts
        exercise.exercise_prerequisites_ids = frozenset(
            usecase_request.exercise_prerequisites_ids
        )
        exercise.lecture_prerequisites_ids = frozenset(
            usecase_request.lecture_prerequisites_ids
        )

        return await self._exercise_repository.update_exercise(exercise)
