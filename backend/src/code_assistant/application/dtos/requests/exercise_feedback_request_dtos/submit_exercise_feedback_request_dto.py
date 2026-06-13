from typing import List


class ProgrammingConceptFeedbackInput:

    def __init__(self, programming_concept_id: int, difficulty: int):
        self._programming_concept_id = programming_concept_id
        self._difficulty = difficulty

    @property
    def programming_concept_id(self) -> int:
        return self._programming_concept_id

    @property
    def difficulty(self) -> int:
        return self._difficulty


class SubmitExerciseFeedbackRequestDTO:

    def __init__(self, exercise_id: int, student_id: int,
            exercise_feedback_comment: str,
            programming_concept_feedbacks: List[ProgrammingConceptFeedbackInput],
        ):

        self._exercise_id = exercise_id
        self._student_id = student_id
        self._programming_concept_feedbacks = programming_concept_feedbacks
        self._exercise_feedback_comment = exercise_feedback_comment


    @property
    def exercise_id(self) -> int:
        return self._exercise_id


    @property
    def student_id(self) -> int:
        return self._student_id


    @property
    def programming_concept_feedbacks(self) -> List[ProgrammingConceptFeedbackInput]:
        return self._programming_concept_feedbacks


    @property
    def exercise_feedback_comment(self) -> str:
        return self._exercise_feedback_comment
