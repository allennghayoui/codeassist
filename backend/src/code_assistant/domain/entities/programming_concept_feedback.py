# Exceptions
from src.code_assistant.domain.exceptions import (
    DifficultyValueOutOfRangeException, MissingInformation
)


class ProgrammingConceptFeedback:

    def __init__(self, programming_concept_id: int, exercise_feedback_id: int,
            difficulty: int, max_difficulty: int
        ):

        missing = [
            field_name for field_name, value in (
                ("programming_concept_id", programming_concept_id),
                ("exercise_feedback_id", exercise_feedback_id),
                ("difficulty", difficulty),
                ("max_difficulty", max_difficulty),
            ) if value is None
        ]
        if missing:
            raise MissingInformation(
                "ProgrammingConceptFeedback missing required field(s): "
                + ", ".join(missing)
            )

        self._programming_concept_id = programming_concept_id
        self._exercise_feedback_id = exercise_feedback_id
        self._max_difficulty = max_difficulty

        self._validate_difficulty(difficulty)
        self._difficulty = difficulty


    @property
    def programming_concept_id(self) -> int:
        return self._programming_concept_id


    @property
    def exercise_feedback_id(self) -> int:
        return self._exercise_feedback_id


    @property
    def difficulty(self) -> int:
        return self._difficulty
    @difficulty.setter
    def difficulty(self, new_difficulty: int):
        self._validate_difficulty(new_difficulty)
        self._difficulty = new_difficulty


    @property
    def max_difficulty(self) -> int:
        return self._max_difficulty
    @max_difficulty.setter
    def max_difficulty(self, new_max_difficulty: int):
        self._max_difficulty = new_max_difficulty


    def _validate_difficulty(self, difficulty):
        if difficulty < 0 or difficulty > self._max_difficulty:
            raise DifficultyValueOutOfRangeException(difficulty)
