# DB Model
from src.code_assistant.infrastructure.db_config import InstitutionAIConfigDBModel

# Domain
from src.code_assistant.domain.entities.institution_ai_config import InstitutionAIConfig

# DB To Entity Converter Interface
from src.code_assistant.infrastructure.utils.db_to_entity_converter_interface \
    import IDBToEntityConverter


class InstitutionAIConfigDBToEntityConverter(
        IDBToEntityConverter[InstitutionAIConfigDBModel, InstitutionAIConfig]
    ):

    @staticmethod
    async def db_to_entity(db_model: InstitutionAIConfigDBModel) -> InstitutionAIConfig:
        return InstitutionAIConfig(
            institution_ai_config_id=db_model.institution_ai_config_id,
            institution_id=db_model.institution_id,
            provider=db_model.provider,
            model=db_model.model,
            api_key_encrypted=db_model.api_key_encrypted,
        )