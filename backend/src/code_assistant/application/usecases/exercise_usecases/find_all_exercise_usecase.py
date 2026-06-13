# Interfaces
from src.code_assistant.application.interfaces.usecase_interface import IUsecase
from src.code_assistant.application.interfaces.repository_interfaces.\
    exercise_repository_interface import IExerciseRepository

# DTOs
from src.code_assistant.application.dtos.requests.exercise_request_dtos.\
    find_all_exercise_request_dto import FindAllExerciseRequestDTO
from src.code_assistant.application.dtos.responses.exercise_response_dtos.\
    find_all_exercise_response_dto import FindAllExerciseResponseDTO

# Exceptions
from src.code_assistant.domain.exceptions import MissingInformation


class FindAllExerciseUsecase(
        IUsecase[FindAllExerciseRequestDTO, FindAllExerciseResponseDTO]
    ):

    def __init__(self, exercise_repository: IExerciseRepository):
        self._repository = exercise_repository


    async def execute(
            self, usecase_request: FindAllExerciseRequestDTO
        ) -> FindAllExerciseResponseDTO:

        if usecase_request is None:
            raise MissingInformation("No target course ID")

        all_exercises = await self._repository.find_all_exercises(
            target_course_id=usecase_request.target_course_id
        )

        return FindAllExerciseResponseDTO(all_exercises=all_exercises)
