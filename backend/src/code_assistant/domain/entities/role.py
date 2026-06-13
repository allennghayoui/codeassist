from typing import List

from src.code_assistant.domain.entities.permission import Permission

from src.code_assistant.domain.exceptions import MissingInformation


class Role:

    def __init__(self, role_id: int, name: str, permissions: List[Permission]):

        missing = [
            field_name for field_name, value in (
                ("role_id", role_id),
                ("name", name),
                ("permissions", permissions),
            ) if value is None
        ]
        if missing:
            raise MissingInformation(
                "Role missing required field(s): " + ", ".join(missing)
            )

        self._role_id = role_id
        self._name = name
        self._permissions = permissions


    @property
    def role_id(self) -> int:
        return self._role_id


    @property
    def name(self) -> str:
        return self._name
    @name.setter
    def name(self, new_name):
        self._name = new_name


    @property
    def permissions(self) -> List[Permission]:
        return self._permissions
    @permissions.setter
    def permissions(self, new_permissions: List[Permission]):
        self._permissions = new_permissions
