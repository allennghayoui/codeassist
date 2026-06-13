# DB Model
from src.code_assistant.infrastructure.db_config import InstitutionDBModel

# Domain Entity
from src.code_assistant.domain.entities.institution import Institution

# DB To Entity Converter Interface
from src.code_assistant.infrastructure.utils.db_to_entity_converter_interface \
    import IDBToEntityConverter


class InstitutionDBToEntityConverter(
        IDBToEntityConverter[InstitutionDBModel, Institution]
    ):
    
    @staticmethod
    async def db_to_entity(db_model: InstitutionDBModel) -> Institution:
        return Institution(
            institution_id=db_model.institution_id,
            name=db_model.name
        )