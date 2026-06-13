# DTOs
from src.code_assistant.application.dtos.responses.exercise_feedback_repsponse_dtos.\
    get_exercise_feedback_summary_response_dto import GetExerciseFeedbackSummaryResponseDTO
from src.code_assistant.application.dtos.requests.exercise_feedback_request_dtos.\
    get_exercise_feedback_summary_request_dto import GetExerciseFeedbackSummaryRequestDTO

# Interfaces
from src.code_assistant.application.interfaces.usecase_interface import IUsecase
from src.code_assistant.application.interfaces.repository_interfaces.\
    exercise_feedback_repository_interface import IExerciseFeedbackRepository


class GetExerciseFeedbackSummaryUsecase(
        IUsecase[
            GetExerciseFeedbackSummaryRequestDTO,
            GetExerciseFeedbackSummaryResponseDTO,
        ]
    ):

    def __init__(self,
            exercise_feedback_repository: IExerciseFeedbackRepository,
        ):
        self._repository = exercise_feedback_repository


    async def execute(
            self, usecase_request: GetExerciseFeedbackSummaryRequestDTO
        ) -> GetExerciseFeedbackSummaryResponseDTO:

        exercise_feedback_summary = await self._repository.\
            get_exercise_feedback_summary(
                exercise_id=usecase_request.exercise_id
            )

        return GetExerciseFeedbackSummaryResponseDTO(
            programming_concept_difficulty_averages=
                exercise_feedback_summary.programming_concept_difficulty_averages
        )
