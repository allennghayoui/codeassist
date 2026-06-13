class DeleteRoleResponseDTO:

    def __init__(self, role_id: int):
        self._role_id = role_id
    
    
    @property
    def role_id(self) -> int:
        return self._role_id