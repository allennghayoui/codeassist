# Interfaces
from src.code_assistant.application.interfaces.usecase_interface import IUsecase
from src.code_assistant.application.interfaces.repository_interfaces.\
    exercise_solution_repository_interface import IExerciseSolutionRepository

# DTOs
from src.code_assistant.application.dtos.requests.exercise_solution_request_dtos.\
    find_all_exercise_solution_request_dto import FindAllExerciseSolutionRequestDTO
from src.code_assistant.application.dtos.responses.exercise_solution_response_dtos.\
    find_all_exercise_solution_response_dto import FindAllExerciseSolutionResponseDTO

# Exceptions
from src.code_assistant.domain.exceptions import NoRecordFound


class FindAllExerciseSolutionUsecase(
        IUsecase[
            FindAllExerciseSolutionRequestDTO,
            FindAllExerciseSolutionResponseDTO,
        ]
    ):

    def __init__(self,
            exercise_solution_repository: IExerciseSolutionRepository
        ):
        self._repository = exercise_solution_repository


    def _build_filter_constraint(self, filters: str | None) -> list[str] | None:

        if filters is None:
            return None

        return filters.split(';')


    async def execute(
            self, usecase_request: FindAllExerciseSolutionRequestDTO
        ) -> FindAllExerciseSolutionResponseDTO:

        filter_constraint = self._build_filter_constraint(usecase_request.filters)

        paginated_exercise_solutions, exercise_solutions_count = \
            await self._repository.find_all_exercise_solution(
                exercise_id=usecase_request.exercise_id,
                page=usecase_request.page,
                exercise_solutions_per_page=
                    usecase_request.exercise_solutions_per_page,
                sort_id=usecase_request.sort_id,
                sort_direction=usecase_request.sort_direction,
                filter_constraint=filter_constraint,
            )

        if paginated_exercise_solutions is None:
            raise NoRecordFound("No exercise solution found!")

        return FindAllExerciseSolutionResponseDTO(
            paginated_exercise_solutions=paginated_exercise_solutions,
            page=usecase_request.page,
            total_exercise_solutions=exercise_solutions_count,
            left_edge=usecase_request.left_edge,
            left_current=usecase_request.left_current,
            right_edge=usecase_request.right_edge,
            right_current=usecase_request.right_current,
            exercise_solutions_per_page=usecase_request.exercise_solutions_per_page
        )
