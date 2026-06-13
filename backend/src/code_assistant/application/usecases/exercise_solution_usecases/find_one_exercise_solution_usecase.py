# Interfaces
from src.code_assistant.application.interfaces.usecase_interface import IUsecase
from src.code_assistant.application.interfaces.repository_interfaces.\
    exercise_solution_repository_interface import IExerciseSolutionRepository

# DTOs
from src.code_assistant.application.dtos.requests.exercise_solution_request_dtos.\
    find_one_exercise_solution_request_dto import FindOneExerciseSolutionRequestDTO
from src.code_assistant.application.dtos.responses.exercise_solution_response_dtos.\
    find_one_exercise_solution_response_dto import FindOneExerciseSolutionResponseDTO

# Exceptions
from src.code_assistant.domain.exceptions import NoRecordFound, MissingInformation


class FindOneExerciseSolutionUsecase(
        IUsecase[
            FindOneExerciseSolutionRequestDTO,
            FindOneExerciseSolutionResponseDTO,
        ]
    ):

    def __init__(self,
            exercise_solution_repository: IExerciseSolutionRepository
        ):
        self._repository = exercise_solution_repository


    async def execute(
            self, usecase_request: FindOneExerciseSolutionRequestDTO
        ) -> FindOneExerciseSolutionResponseDTO:

        if usecase_request.exercise_solution_id:
            exercise_solution = await self._repository.\
                find_one_exercise_solution_by_id(
                    exercise_solution_id=usecase_request.exercise_solution_id
                )
        else:
            if (usecase_request.exercise_id is None
                    or usecase_request.student_id is None):
                raise MissingInformation(
                    "exercise_id and student_id are required to find a "
                    "solution by student and exercise"
                )

            exercise_solution = await self._repository.\
                find_one_exercise_solution_by_student_and_exercise(
                    exercise_id=usecase_request.exercise_id,
                    student_id=usecase_request.student_id
                )

        if exercise_solution is None:
            raise NoRecordFound("Exercise Solution not found")

        return FindOneExerciseSolutionResponseDTO(
            exercise_solution_id=exercise_solution.exercise_solution_id,
            student_id=exercise_solution.student_id,
            exercise_id=exercise_solution.exercise_id,
            student_name=exercise_solution.student_name,
            submitted_on=exercise_solution.submitted_on,
            exercise_solution_content=exercise_solution.exercise_solution_content,
            current_grade=exercise_solution.current_grade,
            max_grade=exercise_solution.max_grade,
            instructor_comments=exercise_solution.instructor_comments,
            exercise_status=exercise_solution.exercise_status
        )
