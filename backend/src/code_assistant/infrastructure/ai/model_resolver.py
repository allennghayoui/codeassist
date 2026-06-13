from __future__ import annotations

from pydantic_ai.models import Model

from src.code_assistant.application.interfaces.repository_interfaces.\
    institution_ai_config_repository_interface import \
    IInstitutionAIConfigRepository
from src.code_assistant.domain.exceptions import (
    AINotConfigured,
)
from src.code_assistant.infrastructure.ai.config_cipher import ConfigCipher
from src.code_assistant.infrastructure.ai.model_factory import ModelFactory

class ModelResolver:

    def __init__(self, config_repository: IInstitutionAIConfigRepository,
            cipher: ConfigCipher):
        
        self._config_repository = config_repository
        self._cipher = cipher

    
    async def resolve(self, institution_id: int) -> Model:
        config = await self._config_repository.find_one_institution_ai_config(
            institution_id=institution_id
        )

        if config is None:
            raise AINotConfigured(
                "This institution has not configured an AI provider."
            )

        api_key = self._cipher.decrypt(config.api_key_encrypted)
        return ModelFactory.build_model(
            config.provider, config.model, api_key
        )
