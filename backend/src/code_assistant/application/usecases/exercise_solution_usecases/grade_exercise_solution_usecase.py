# Interfaces
from src.code_assistant.application.interfaces.usecase_interface import IUsecase
from src.code_assistant.application.interfaces.repository_interfaces.\
    exercise_solution_repository_interface import IExerciseSolutionRepository
from src.code_assistant.application.interfaces.repository_interfaces.\
    exercise_repository_interface import IExerciseRepository

# DTOs
from src.code_assistant.application.dtos.requests.exercise_solution_request_dtos.\
    grade_exercise_solution_request_dto import GradeExerciseSolutionRequestDTO
from src.code_assistant.application.dtos.responses.exercise_solution_response_dtos.\
    grade_exercise_solution_response_dto import GradeExerciseSolutionResponseDTO

# Exceptions
from src.code_assistant.domain.exceptions import (
    MissingInformation, NoRecordFound
)


class GradeExerciseSolutionUsecase(
        IUsecase[
            GradeExerciseSolutionRequestDTO,
            GradeExerciseSolutionResponseDTO,
        ]
    ):

    def __init__(self,
            exercise_solution_repository: IExerciseSolutionRepository,
            exercise_repository: IExerciseRepository,
        ):
        self._exercise_solution_repository = exercise_solution_repository
        self._exercise_repository = exercise_repository


    async def execute(
            self, usecase_request: GradeExerciseSolutionRequestDTO
        ) -> GradeExerciseSolutionResponseDTO:

        if not usecase_request:
            raise MissingInformation(
                "Required information to grade an exercise_solution is missing"
            )

        exercise = await self._exercise_repository.find_one_exercise(
            exercise_id=usecase_request.exercise_id
        )

        if exercise is None:
            raise NoRecordFound(
                f"Exercise {usecase_request.exercise_id} not found"
            )

        if exercise.max_grade is None:
            raise MissingInformation(
                f"Exercise {usecase_request.exercise_id} has no max grade; "
                "cannot grade a solution"
            )

        exercise_solution = await self._exercise_solution_repository.\
            find_one_exercise_solution_by_id(
                exercise_solution_id=usecase_request.exercise_solution_id
            )

        if exercise_solution is None:
            raise NoRecordFound("Exercise solution not found")

        exercise_solution.grade(
            grade=usecase_request.current_grade,
            max_grade=exercise.max_grade,
            instructor_comments=usecase_request.instructor_comments,
        )

        updated_exercise_solution = await self._exercise_solution_repository.\
            update_exercise_solution(exercise_solution)

        return GradeExerciseSolutionResponseDTO(
            exercise_solution_id=updated_exercise_solution.exercise_solution_id,
            exercise_id=updated_exercise_solution.exercise_id,
            student_id=updated_exercise_solution.student_id,
            exercise_solution_content=updated_exercise_solution.\
                exercise_solution_content,
            student_name=updated_exercise_solution.student_name,
            submitted_on=updated_exercise_solution.submitted_on,
            current_grade=usecase_request.current_grade,
            max_grade=exercise.max_grade,
            instructor_comments=usecase_request.instructor_comments,
            exercise_status=updated_exercise_solution.exercise_status
        )
