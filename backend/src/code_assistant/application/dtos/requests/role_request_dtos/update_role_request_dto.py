from typing import List

from src.code_assistant.domain.entities.permission import Permission


class UpdateRoleRequestDTO:
    def __init__(self, role_id: int, institution_id: int, name: str,
            permissions: List[Permission]):
        self._role_id = role_id
        self._institution_id = institution_id
        self._name = name
        self._permissions = permissions


    @property
    def role_id(self) -> int:
        return self._role_id


    @property
    def institution_id(self) -> int:
        return self._institution_id


    @property
    def name(self) -> str:
        return self._name


    @property
    def permissions(self) -> List[Permission]:
        return self._permissions
