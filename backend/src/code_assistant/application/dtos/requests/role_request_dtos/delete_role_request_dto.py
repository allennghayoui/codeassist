class DeleteRoleRequestDTO:
    
    def __init__(self, role_id: int, institution_id: int):
        self._role_id = role_id
        self._institution_id = institution_id


    @property
    def role_id(self) -> int:
        return self._role_id


    @property
    def institution_id(self) -> int:
        return self._institution_id
