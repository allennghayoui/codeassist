from abc import ABC, abstractmethod
from typing import List

from src.code_assistant.domain.entities.exercise_feedback_summary import ExerciseFeedbackSummary
from src.code_assistant.application.dtos.requests.exercise_feedback_request_dtos.submit_exercise_feedback_request_dto import ProgrammingConceptFeedbackInput
from src.code_assistant.domain.entities.exercise_feedback import ExerciseFeedback


class IExerciseFeedbackRepository(ABC):
    
    @abstractmethod
    async def create_exercise_feedback(self,
            exercise_id: int, student_id: int,
            exercise_feedback_comment: str,
            programming_concept_feedbacks: List[ProgrammingConceptFeedbackInput]
        ) -> ExerciseFeedback:
        ...
    
    
    @abstractmethod
    async def get_exercise_feedback_summary(self, exercise_id: int
        ) -> ExerciseFeedbackSummary:
        ...