# DTOs
from src.code_assistant.application.dtos.responses.exercise_feedback_repsponse_dtos.\
    submit_exercise_feedback_response_dto import SubmitExerciseFeedbackResponseDTO
from src.code_assistant.application.dtos.requests.exercise_feedback_request_dtos.\
    submit_exercise_feedback_request_dto import SubmitExerciseFeedbackRequestDTO

# Interfaces
from src.code_assistant.application.interfaces.usecase_interface import IUsecase
from src.code_assistant.application.interfaces.repository_interfaces.\
    exercise_feedback_repository_interface import IExerciseFeedbackRepository


class SubmitExerciseFeedbackUsecase(
        IUsecase[SubmitExerciseFeedbackRequestDTO, SubmitExerciseFeedbackResponseDTO]
    ):

    def __init__(self,
            exercise_feedback_repository: IExerciseFeedbackRepository,
        ):
        self._repository = exercise_feedback_repository


    async def execute(
            self, usecase_request: SubmitExerciseFeedbackRequestDTO
        ) -> SubmitExerciseFeedbackResponseDTO:

        exercise_feedback = await self._repository.create_exercise_feedback(
            exercise_id=usecase_request.exercise_id,
            student_id=usecase_request.student_id,
            exercise_feedback_comment=usecase_request.exercise_feedback_comment,
            programming_concept_feedbacks=usecase_request.programming_concept_feedbacks
        )

        return SubmitExerciseFeedbackResponseDTO(
            exercise_feedback_id=exercise_feedback.exercise_feedback_id,
            exercise_feedback_comment=exercise_feedback.exercise_feedback_comment,
            programming_concept_feedbacks=exercise_feedback.programming_concept_feedbacks
        )
