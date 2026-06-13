from typing import List


from src.code_assistant.domain.entities.programming_concept_difficulty_average \
    import ProgrammingConceptDifficultyAverage


class GetExerciseFeedbackSummaryResponseDTO:
    
    def __init__(self, programming_concept_difficulty_averages:
            List[ProgrammingConceptDifficultyAverage]
        ):
        
        self._programming_concept_difficulty_averages=\
                programming_concept_difficulty_averages
    
    
    @property
    def programming_concept_difficulty_averages(self) -> List[ProgrammingConceptDifficultyAverage]:
        return self._programming_concept_difficulty_averages