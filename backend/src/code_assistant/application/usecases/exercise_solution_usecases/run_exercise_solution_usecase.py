# Interfaces
from src.code_assistant.application.interfaces.usecase_interface import IUsecase
from src.code_assistant.application.interfaces.code_runner_interface \
    import ICodeRunner
from src.code_assistant.application.interfaces.repository_interfaces.\
    exercise_repository_interface import IExerciseRepository

# Services
from src.code_assistant.application.services.unittest_verdict import (
    build_harness, parse_verdict,
)

# DTOs
from src.code_assistant.application.dtos.responses.exercise_solution_response_dtos\
    .run_exercise_solution_response_dto import RunExerciseSolutionResponseDTO
from src.code_assistant.application.dtos.requests.exercise_solution_request_dtos.\
    run_exercise_solution_request_dto import RunExerciseSolutionRequestDTO

# Exceptions
from src.code_assistant.domain.exceptions import MissingInformation, NoRecordFound


class RunExerciseSolutionUsecase(
        IUsecase[RunExerciseSolutionRequestDTO, RunExerciseSolutionResponseDTO]
    ):

    def __init__(self, code_runner: ICodeRunner,
            exercise_repository: IExerciseRepository
        ):
        self._code_runner = code_runner
        self._exercise_repository = exercise_repository


    async def execute(
            self, usecase_request: RunExerciseSolutionRequestDTO
        ) -> RunExerciseSolutionResponseDTO:

        if not usecase_request:
            raise MissingInformation(
                "Required information to run the exercise solution is missing."
            )

        exercise = await self._exercise_repository.find_one_exercise(
            exercise_id=usecase_request.exercise_id
        )
        if exercise is None:
            raise NoRecordFound(
                f"Exercise {usecase_request.exercise_id} not found"
            )
        if exercise.unit_tests is None:
            raise MissingInformation(
                f"Exercise {usecase_request.exercise_id} has no unit tests"
            )

        if usecase_request.exercise_solution_content is not None:
            student_solution = usecase_request.exercise_solution_content.strip()
        else:
            student_solution = ""

        solution_source = "\n\n".join([student_solution, exercise.unit_tests.strip()])
        execution_result = await self._code_runner.run_code(
            build_harness(solution_source), language=exercise.programming_language.value.lower()
        )
        verdict = parse_verdict(execution_result)


        return RunExerciseSolutionResponseDTO(
            outcome=verdict["outcome"],
            summary=verdict["summary"],
            failures=verdict["failures"],
            stdout=verdict["stdout"],
            duration_ms=verdict["durationMs"],
        )
