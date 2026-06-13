from abc import ABC, abstractmethod
from typing import Optional

from src.code_assistant.domain.entities.institution_ai_config import \
    InstitutionAIConfig


class IInstitutionAIConfigRepository(ABC):
    @abstractmethod
    async def find_one_institution_ai_config(self, institution_id: int
        ) -> Optional[InstitutionAIConfig]:
        ...
    

    @abstractmethod
    async def upsert_institution_ai_config(self, institution_id: int,
                provider: str, model: str, api_key_encrypted: str
            ) -> InstitutionAIConfig:
        ...

