from typing import List, Optional
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

# Interfaces
from src.code_assistant.application.interfaces.repository_interfaces.\
    role_repository_interface import IRoleRepository

# Domain Entities
from src.code_assistant.domain.entities.role import Role
from src.code_assistant.domain.entities.permission import Permission

# DB Models
from src.code_assistant.infrastructure.db_config import (
    RoleDBModel,
    t_role_permission_db_model,
)

# DB To Entity Converter
from src.code_assistant.infrastructure.utils.db_to_entity_converters.\
    role_db_to_entity_converter import RoleDBToEntityConverter

# Exceptions
from src.code_assistant.domain.exceptions import AlreadyExists, NoRecordFound


class RoleRepository(IRoleRepository):

    def __init__(self, db: AsyncSession):
        self._db = db

    async def create_role(self, institution_id: int, name: str,
            permissions: List[Permission]
        ) -> Role:
        try:
            existing_role = (await self._db.execute(
                select(RoleDBModel).filter_by(
                    institution_id=institution_id, name=name
                )
            )).scalar_one_or_none()

            if existing_role is not None:
                raise AlreadyExists(f'Role "{name}" already exists.')

            role = RoleDBModel(
                institution_id=institution_id,
                name=name,
            )
            self._db.add(role)
            await self._db.flush()

            for permission in permissions:
                await self._db.execute(
                    t_role_permission_db_model.insert().values(
                        role_id=role.role_id,
                        permission=permission.value,
                    )
                )

            await self._db.commit()
        except Exception:
            await self._db.rollback()
            raise
        else:
            return Role(
                role_id=role.role_id,
                name=role.name,
                permissions=permissions,
            )

    async def find_one_role(self, role_id: int, institution_id: int
        ) -> Optional[Role]:
        role = (await self._db.execute(
            select(RoleDBModel).filter_by(
                role_id=role_id, institution_id=institution_id
            )
        )).scalar_one_or_none()

        if role is None:
            return None

        return await RoleDBToEntityConverter.db_to_entity(role)

    async def find_all_roles(self, institution_id: int) -> List[Role]:
        roles_db = (await self._db.execute(
            select(RoleDBModel).filter_by(institution_id=institution_id)
        )).scalars().all()

        roles = []
        for role_db in roles_db:
            roles.append(await RoleDBToEntityConverter.db_to_entity(role_db))
        return roles

    async def update_role(
            self, role_id: int, institution_id: int, name: str,
            permissions: List[Permission]
        ) -> Role:
        try:
            role_db = (await self._db.execute(
                select(RoleDBModel).filter_by(
                    role_id=role_id, institution_id=institution_id
                )
            )).scalar_one_or_none()

            if role_db is None:
                raise NoRecordFound(f"Role {role_id} not found.")

            role_db.name = name

            await self._db.execute(
                t_role_permission_db_model.delete().where(
                    t_role_permission_db_model.c.role_id == role_id
                )
            )
            for permission in permissions:
                await self._db.execute(
                    t_role_permission_db_model.insert().values(
                        role_id=role_id,
                        permission=permission.value,
                    )
                )

            await self._db.commit()
        except Exception:
            await self._db.rollback()
            raise
        else:
            return Role(
                role_id=role_db.role_id,
                name=role_db.name,
                permissions=permissions,
            )

    async def delete_role(self, role_id: int, institution_id: int) -> int:
        try:
            role = (await self._db.execute(
                select(RoleDBModel).filter_by(
                    role_id=role_id, institution_id=institution_id
                )
            )).scalar_one_or_none()

            if role is None:
                raise NoRecordFound(f"Role {role_id} not found.")

            await self._db.delete(role)
            await self._db.commit()
        except Exception:
            await self._db.rollback()
            raise
        else:
            return role_id