from typing import List

from src.code_assistant.domain.entities.programming_concept_feedback import ProgrammingConceptFeedback


class ExerciseFeedback:
    
    def __init__(self, exercise_feedback_id: int, exercise_feedback_comment: str,
            programming_concept_feedbacks: List[ProgrammingConceptFeedback]
        ):
        
        self._exercise_feedback_id = exercise_feedback_id
        self._exercise_feedback_comment = exercise_feedback_comment
        self._programming_concept_feedbacks = programming_concept_feedbacks
    
    
    @property
    def exercise_feedback_id(self) -> int:
        return self._exercise_feedback_id
    
    
    @property
    def exercise_feedback_comment(self) -> str:
        return self._exercise_feedback_comment
    @exercise_feedback_comment.setter
    def exercise_feedback_comment(self, new_exercise_feedback_comment: str):
        self._exercise_feedback_comment = new_exercise_feedback_comment
    
    
    @property
    def programming_concept_feedbacks(self) -> List[ProgrammingConceptFeedback]:
        return self._programming_concept_feedbacks
    @programming_concept_feedbacks.setter
    def programming_concept_feedbacks(self, 
            new_programming_concept_feedbacks: List[ProgrammingConceptFeedback]
        ):
        self._programming_concept_feedbacks = new_programming_concept_feedbacks
