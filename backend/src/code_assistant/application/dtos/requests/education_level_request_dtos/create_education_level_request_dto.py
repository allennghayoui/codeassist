class CreateEducationLevelRequestDTO:

    def __init__(self, institution_id: int, name: str):
        self._institution_id = institution_id
        self._name = name
    
    
    @property
    def institution_id(self) -> int:
        return self._institution_id
    
    
    @property
    def name(self) -> str:
        return self._name