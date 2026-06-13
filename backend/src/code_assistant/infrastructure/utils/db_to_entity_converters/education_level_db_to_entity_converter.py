# DB Model
from src.code_assistant.infrastructure.db_config import EducationLevelDBModel

# Domain Entity
from src.code_assistant.domain.entities.education_level import EducationLevel

# DB To Entity Converter Interface
from src.code_assistant.infrastructure.utils.db_to_entity_converter_interface \
    import IDBToEntityConverter


class EducationLevelDBToEntityConverter(
        IDBToEntityConverter[EducationLevelDBModel, EducationLevel]
    ):
    
    @staticmethod
    async def db_to_entity(db_model: EducationLevelDBModel) -> EducationLevel:
        return EducationLevel(
            education_level_id=db_model.education_level_id,
            name=db_model.name
        )