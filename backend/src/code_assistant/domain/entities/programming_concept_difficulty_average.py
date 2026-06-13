from src.code_assistant.domain.exceptions import MissingInformation


class ProgrammingConceptDifficultyAverage:

    def __init__(self, programming_concept_name: str, difficulty_average: float,
            max_difficulty: int
        ):

        missing = [
            field_name for field_name, value in (
                ("programming_concept_name", programming_concept_name),
                ("difficulty_average", difficulty_average),
                ("max_difficulty", max_difficulty),
            ) if value is None
        ]
        if missing:
            raise MissingInformation(
                "ProgrammingConceptDifficultyAverage missing required field(s): "
                + ", ".join(missing)
            )

        self._programming_concept_name = programming_concept_name
        self._difficulty_average = difficulty_average
        self._max_difficulty = max_difficulty


    @property
    def programming_concept_name(self) -> str:
        return self._programming_concept_name
    @programming_concept_name.setter
    def programming_concept_name(self, new_programming_concept_name: str):
        self._programming_concept_name = new_programming_concept_name


    @property
    def difficulty_average(self) -> float:
        return self._difficulty_average
    @difficulty_average.setter
    def difficulty_average(self, new_difficulty_average: float):
        self._difficulty_average = new_difficulty_average


    @property
    def max_difficulty(self) -> int:
        return self._max_difficulty
    @max_difficulty.setter
    def max_difficulty(self, new_max_difficulty: int):
        self._max_difficulty = new_max_difficulty
