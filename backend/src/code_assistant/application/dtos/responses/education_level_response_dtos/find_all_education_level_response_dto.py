from typing import List

from src.code_assistant.domain.entities.education_level import EducationLevel


class FindAllEducationLevelResponseDTO:
    
    def __init__(self, all_education_levels: List[EducationLevel]):
        
        self._all_education_levels = all_education_levels
    
    
    @property
    def all_education_levels(self) -> List[EducationLevel]:
        return self._all_education_levels