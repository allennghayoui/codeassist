# Entities
from src.code_assistant.domain.entities.exercise import Exercise

# Interfaces
from src.code_assistant.application.interfaces.usecase_interface import IUsecase
from src.code_assistant.application.interfaces.repository_interfaces.\
    exercise_repository_interface import IExerciseRepository

# DTOs
from src.code_assistant.application.dtos.requests.exercise_request_dtos.\
    find_one_exercise_request_dto import FindOneExerciseRequestDTO

# Exceptions
from src.code_assistant.domain.exceptions import (
    MissingInformation, NoRecordFound
)


class FindOneExerciseUsecase(IUsecase[FindOneExerciseRequestDTO, Exercise]):

    def __init__(self, exercise_repository: IExerciseRepository):
        self._repository = exercise_repository


    async def execute(self, usecase_request: FindOneExerciseRequestDTO) -> Exercise:

        if not usecase_request:
            raise MissingInformation("Missing Exercise ID.")

        exercise = await self._repository.find_one_exercise(
            exercise_id=usecase_request.exercise_id
        )

        if exercise is None:
            raise NoRecordFound("Exercise not found")

        return exercise
