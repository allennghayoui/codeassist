import unittest
from unittest.mock import AsyncMock

from cryptography.fernet import Fernet
from pydantic_ai.models.anthropic import AnthropicModel
from pydantic_ai.models.openai import OpenAIChatModel

from src.code_assistant.domain.entities.institution_ai_config import \
    InstitutionAIConfig
from src.code_assistant.domain.exceptions import (
    AINotConfigured, UnsupportedAIProvider,
)
from src.code_assistant.infrastructure.ai.config_cipher import ConfigCipher
from src.code_assistant.infrastructure.ai.model_resolver import ModelResolver


class TestModelResolver(unittest.IsolatedAsyncioTestCase):

    def setUp(self):
        self.cipher = ConfigCipher(Fernet.generate_key())
    

    def _resolver_with(self, config):
        repo = AsyncMock()
        repo.find_one_institution_ai_config.return_value = config
        return ModelResolver(config_repository=repo, cipher=self.cipher)
    

    def _config(self, provider: str) -> InstitutionAIConfig:
        return InstitutionAIConfig(
            institution_id=1, provider=provider, model="some-model",
            api_key_encrypted=self.cipher.encrypt("sk-fake-key"),
        )
    

    async def test_resolves_openai_model(self):
        resolver = self._resolver_with(self._config("openai"))

        self.assertIsInstance(await resolver.resolve(1), OpenAIChatModel)

    
    async def test_resolves_anthropic_model(self):
        resolver = self._resolver_with(self._config("anthropic"))
        
        self.assertIsInstance(await resolver.resolve(1), AnthropicModel)
    

    async def test_no_config_raises_ai_not_configured(self):
        resolver = self._resolver_with(None)

        with self.assertRaises(AINotConfigured):
            await resolver.resolve(1)
    

    async def test_unknown_provider_raises_unsupported(self):
        resolver = self._resolver_with(self._config("weirdprovider"))

        with self.assertRaises(UnsupportedAIProvider):
            await resolver.resolve(1)