from typing import List

from src.code_assistant.domain.entities.role import Role


class FindAllRoleResponseDTO:

    def __init__(self, all_roles: List[Role]):
        self._all_roles = all_roles
    
    
    @property
    def all_roles(self) -> List[Role]:
        return self._all_roles