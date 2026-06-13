from typing import List
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.ext.asyncio import AsyncSession


# Interfaces
from src.code_assistant.application.interfaces.repository_interfaces.\
    education_level_repository_interface import IEducationLevelRepository

# Domain Entities
from src.code_assistant.domain.entities.education_level import EducationLevel

# DB Models
from src.code_assistant.infrastructure.db_config import (
    EducationLevelDBModel, InstitutionDBModel
)

# DB To Entity Converter
from src.code_assistant.infrastructure.utils.db_to_entity_converters.\
    education_level_db_to_entity_converter import EducationLevelDBToEntityConverter

# Exceptions
from src.code_assistant.domain.exceptions import AlreadyExists, NoRecordFound


class EducationLevelRepository(IEducationLevelRepository):

    def __init__(self, db: AsyncSession):
        self._db = db

    async def create_education_level(self, institution_id: int, name: str
            ) -> EducationLevel:

        try:
            institution = (await self._db.execute(
                select(InstitutionDBModel).filter_by(institution_id=institution_id)
            )).scalar_one_or_none()

            if institution is None:
                raise NoRecordFound("Institution not found.")

            existing_education_level = (await self._db.execute(
                select(EducationLevelDBModel).filter_by(
                    institution_id=institution_id, name=name
                )
            )).scalar_one_or_none()

            if existing_education_level is not None:
                raise AlreadyExists

            education_level = EducationLevelDBModel(name=name)
            education_level.institution = institution

            self._db.add(education_level)
            await self._db.commit()
        except Exception:
            await self._db.rollback()
            raise
        else:
            return await EducationLevelDBToEntityConverter.db_to_entity(
                education_level
            )

    async def find_all_education_levels(self, institution_id: int) -> List[EducationLevel]:

        result = await self._db.execute(
            select(EducationLevelDBModel).filter_by(institution_id=institution_id)
        )
        education_levels_db = result.scalars().all()

        education_levels = []
        for education_level_db in education_levels_db:
            education_level = await EducationLevelDBToEntityConverter.db_to_entity(
                education_level_db
            )
            education_levels.append(education_level)

        return education_levels

    async def update_education_level(self, education_level_id: int,
            institution_id: int, name: str
        ) -> EducationLevel:

        try:
            education_level = (await self._db.execute(
                select(EducationLevelDBModel).filter_by(
                    education_level_id=education_level_id,
                    institution_id=institution_id
                )
            )).scalar_one_or_none()

            if education_level is None:
                raise NoRecordFound(f"Education Level {name} not found.")

            education_level.name = name
            await self._db.commit()
        except Exception:
            await self._db.rollback()
            raise
        else:
            return await EducationLevelDBToEntityConverter.db_to_entity(
                education_level
            )

    async def delete_education_level(self, education_level_id: int,
            institution_id: int) -> int:

        try:
            education_level = (await self._db.execute(
                select(EducationLevelDBModel).filter_by(
                    education_level_id=education_level_id,
                    institution_id=institution_id
                )
            )).scalar_one_or_none()

            if education_level is None:
                raise NoRecordFound(
                    f"Education Level {education_level_id} not found."
                )

            await self._db.delete(education_level)
            await self._db.commit()
        except Exception:
            await self._db.rollback()
            raise
        else:
            return education_level_id