# DB Model
from src.code_assistant.infrastructure.db_config import DifficultyLevelDBModel

# Domain Entity
from src.code_assistant.domain.entities.difficulty_level import DifficultyLevel

# DB To Entity Converter Interface
from src.code_assistant.infrastructure.utils.db_to_entity_converter_interface \
    import IDBToEntityConverter


class DifficultyLevelDBToEntityConverter(
        IDBToEntityConverter[DifficultyLevelDBModel, DifficultyLevel]
    ):
    
    @staticmethod
    async def db_to_entity(db_model: DifficultyLevelDBModel) -> DifficultyLevel:
        return DifficultyLevel(
            difficulty_level_id=db_model.difficulty_level_id,
            name=db_model.name
        )