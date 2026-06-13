class CreateEducationLevelResponseDTO:
    
    def __init__(self, education_level_id: int, name: str):
        
        self._education_level_id = education_level_id
        self._name = name
    
    
    @property
    def education_level_id(self) -> int:
        return self._education_level_id
    
    
    @property
    def name (self) -> str:
        return self._name