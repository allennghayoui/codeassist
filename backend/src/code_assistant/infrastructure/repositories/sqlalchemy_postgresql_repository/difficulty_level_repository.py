from datetime import datetime
from typing import List, Optional, Dict
from sqlalchemy import asc, desc, select, func
from sqlalchemy.orm import aliased, selectinload
from sqlalchemy.ext.asyncio import AsyncSession

# Interfaces
from src.code_assistant.application.interfaces.repository_interfaces.\
    difficulty_level_repository_interface import IDifficultyLevelRepository

# Domain Entities
from src.code_assistant.domain.entities.difficulty_level import DifficultyLevel

# DB Models
from src.code_assistant.infrastructure.db_config import DifficultyLevelDBModel

# DB To Entity Converter
from src.code_assistant.infrastructure.utils.db_to_entity_converters.\
    difficulty_level_db_to_entity_converter import DifficultyLevelDBToEntityConverter


class DifficultyLevelRepository(IDifficultyLevelRepository):

    def __init__(self, db: AsyncSession):
        self._db = db
    

    async def find_all_difficulty_level(self) -> List[DifficultyLevel]:
        result = await self._db.execute(
            select(DifficultyLevelDBModel)
        )

        return [
            await DifficultyLevelDBToEntityConverter.db_to_entity(row)
            for row in result.scalars().all()
        ]