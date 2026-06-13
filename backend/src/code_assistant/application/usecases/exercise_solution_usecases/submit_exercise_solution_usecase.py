from datetime import datetime, timezone

# Entities
from src.code_assistant.domain.entities.exercise_status import ExerciseStatus

# Interfaces
from src.code_assistant.application.interfaces.usecase_interface import IUsecase
from src.code_assistant.application.interfaces.repository_interfaces.\
    exercise_solution_repository_interface import IExerciseSolutionRepository
from src.code_assistant.application.interfaces.repository_interfaces.\
    exercise_repository_interface import IExerciseRepository
from src.code_assistant.application.interfaces.repository_interfaces.\
    account_repository_interface import IAccountRepository

# DTOs
from src.code_assistant.application.dtos.requests.exercise_solution_request_dtos.\
    submit_exercise_solution_request_dto import \
        SubmitExerciseSolutionRequestDTO
from src.code_assistant.application.dtos.responses.exercise_solution_response_dtos.\
    submit_exercise_solution_response_dto import \
        SubmitExerciseSolutionResponseDTO

# Exceptions
from src.code_assistant.domain.exceptions import MissingInformation, NoRecordFound


class SubmitExerciseSolutionUsecase(
        IUsecase[
            SubmitExerciseSolutionRequestDTO,
            SubmitExerciseSolutionResponseDTO,
        ]
    ):

    def __init__(self,
            exercise_solution_repository: IExerciseSolutionRepository,
            account_repository: IAccountRepository,
            exercise_repository: IExerciseRepository,
        ):
        self._exercise_solution_repository = exercise_solution_repository
        self._account_repository = account_repository
        self._exercise_repository = exercise_repository


    async def execute(
            self, usecase_request: SubmitExerciseSolutionRequestDTO
        ) -> SubmitExerciseSolutionResponseDTO:

        if not usecase_request:
            raise MissingInformation(
                "Required information to insert an exercise_solution is missing"
            )

        exercise = await self._exercise_repository.find_one_exercise(
            exercise_id=usecase_request.exercise_id
        )
        if exercise is None:
            raise NoRecordFound(
                f"Exercise {usecase_request.exercise_id} not found"
            )

        student = await self._account_repository.find_one_account_by_id(
            account_id=usecase_request.student_id
        )
        if student is None:
            raise NoRecordFound(
                f"Student account {usecase_request.student_id} not found"
            )

        submitted_on = datetime.now(timezone.utc)

        exercise_solution = await self._exercise_solution_repository.\
            submit_exercise_solution(
                student=student,
                exercise=exercise,
                exercise_solution_content=usecase_request.exercise_solution_content,
                exercise_status=ExerciseStatus.SUBMITTED,
                submitted_on=submitted_on
            )

        return SubmitExerciseSolutionResponseDTO(
            exercise_solution_id=exercise_solution.exercise_solution_id,
            exercise_id=exercise_solution.exercise_id,
            student_id=exercise_solution.student_id,
            exercise_solution_content=exercise_solution.exercise_solution_content,
            exercise_status=exercise_solution.exercise_status
        )
