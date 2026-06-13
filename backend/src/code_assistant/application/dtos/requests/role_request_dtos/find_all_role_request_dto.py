class FindAllRoleRequestDTO:

    def __init__(self, target_institution_id: int):
        self._target_institution_id = target_institution_id
    
    
    @property
    def target_institution_id(self) -> int:
        return self._target_institution_id