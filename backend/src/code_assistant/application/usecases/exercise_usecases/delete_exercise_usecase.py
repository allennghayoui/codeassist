# Interfaces
from src.code_assistant.application.interfaces.usecase_interface import IUsecase
from src.code_assistant.application.interfaces.repository_interfaces.\
    exercise_repository_interface import IExerciseRepository

# DTOs
from src.code_assistant.application.dtos.requests.exercise_request_dtos.\
    delete_exercise_request_dto import DeleteExerciseRequestDTO
from src.code_assistant.application.dtos.responses.exercise_response_dtos.\
    delete_exercise_response_dto import DeleteExerciseResponseDTO

# Exceptions
from src.code_assistant.domain.exceptions import (
    MissingInformation, NoRecordFound
)


class DeleteExerciseUsecase(
        IUsecase[DeleteExerciseRequestDTO, DeleteExerciseResponseDTO]
    ):

    def __init__(self, exercise_repository: IExerciseRepository):
        self._repository = exercise_repository


    async def execute(
            self, usecase_request: DeleteExerciseRequestDTO
        ) -> DeleteExerciseResponseDTO:

        if not usecase_request:
            raise MissingInformation(
                "Exercise ID required to delete an exercise is missing"
            )

        deleted_exercise_id = await self._repository.delete_exercise(
            exercise_id=usecase_request.exercise_id
        )

        if deleted_exercise_id is None:
            raise NoRecordFound("Exercise not found")

        return DeleteExerciseResponseDTO(exercise_id=deleted_exercise_id)
