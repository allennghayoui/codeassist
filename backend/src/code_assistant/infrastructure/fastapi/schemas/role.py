from __future__ import annotations

from pydantic import field_validator

from src.code_assistant.infrastructure.fastapi.schemas.base import CamelModel


class PermissionResponse(CamelModel):
    name: str


class RoleResponse(CamelModel):
    role_id: int
    name: str
    permissions: list[PermissionResponse]

    @field_validator("permissions", mode="before")
    @classmethod
    def _normalize_permissions(cls, value):
        normalized = []
        for permission in value:
            if isinstance(permission, dict):
                normalized.append(permission)
            elif hasattr(permission, "value"):          # Permission enum
                normalized.append({"name": permission.value})
            else:                                        # plain string
                normalized.append({"name": str(permission)})
        return normalized


class RoleDeletedResponse(CamelModel):
    role_id: int
