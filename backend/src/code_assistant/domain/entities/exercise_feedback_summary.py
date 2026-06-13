from typing import List

from src.code_assistant.domain.entities.programming_concept_difficulty_average\
    import ProgrammingConceptDifficultyAverage

from src.code_assistant.domain.exceptions import MissingInformation


class ExerciseFeedbackSummary:

    def __init__(self, programming_concept_difficulty_averages:
                List[ProgrammingConceptDifficultyAverage]
        ):

        if programming_concept_difficulty_averages is None:
            raise MissingInformation(
                "ExerciseFeedbackSummary missing required field(s): "
                "programming_concept_difficulty_averages"
            )

        self._programming_concept_difficulty_averages=\
                programming_concept_difficulty_averages


    @property
    def programming_concept_difficulty_averages(self) -> List[ProgrammingConceptDifficultyAverage]:
        return self._programming_concept_difficulty_averages
    @programming_concept_difficulty_averages.setter
    def programming_concept_difficulty_averages(self,
            new_difficulty_averages: List[ProgrammingConceptDifficultyAverage]
        ):
        self._programming_concept_difficulty_averages = new_difficulty_averages
