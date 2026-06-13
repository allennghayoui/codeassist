class FindAllEducationLevelRequestDTO:

    def __init__(self, institution_id: int):
        self._institution_id = institution_id
    
    
    @property
    def institution_id(self) -> int:
        return self._institution_id