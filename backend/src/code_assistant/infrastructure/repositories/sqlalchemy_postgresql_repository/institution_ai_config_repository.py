from typing import Optional
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession


# Interface
from src.code_assistant.application.interfaces.repository_interfaces.\
    institution_ai_config_repository_interface import \
        IInstitutionAIConfigRepository

# Domain Entity
from src.code_assistant.domain.entities.institution_ai_config import \
    InstitutionAIConfig

# DB Model
from src.code_assistant.infrastructure.db_config import InstitutionAIConfigDBModel

# DB To Entity Converter
from src.code_assistant.infrastructure.utils.db_to_entity_converters.\
    institution_ai_config_db_to_entity_converter import \
        InstitutionAIConfigDBToEntityConverter


class InstitutionAIConfigRepository(IInstitutionAIConfigRepository):

    def __init__(self, db: AsyncSession):
        self._db = db
    

    async def find_one_institution_ai_config(self, institution_id: int
            ) -> Optional[InstitutionAIConfig]:
        
        query = select(InstitutionAIConfigDBModel).filter_by(
            institution_id=institution_id
        )

        result = await self._db.execute(query)
        db_model = result.scalar()

        if db_model is None:
            return None

        return await InstitutionAIConfigDBToEntityConverter.db_to_entity(db_model)
    

    async def upsert_institution_ai_config(self, institution_id: int, provider: str,
                model: str, api_key_encrypted: str
            ) -> InstitutionAIConfig:
        
        try:
            query = select(InstitutionAIConfigDBModel).filter_by(
                institution_id=institution_id
            )

            result = await self._db.execute(query)
            db_model = result.scalar()

            if db_model is None:
                db_model = InstitutionAIConfigDBModel(
                    institution_id=institution_id,
                    provider=provider,
                    model=model,
                    api_key_encrypted=api_key_encrypted,
                )

                self._db.add(db_model)
            else:
                db_model.provider = provider
                db_model.model = model
                db_model.api_key_encrypted = api_key_encrypted
            
            await self._db.commit()
        except Exception:
            await self._db.rollback()
            raise
        else:
            return await InstitutionAIConfigDBToEntityConverter.db_to_entity(db_model)