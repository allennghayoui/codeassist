import unittest
from unittest.mock import AsyncMock

from cryptography.fernet import Fernet

from src.code_assistant.application.dtos.requests.institution_request_dtos.\
        set_institution_ai_config_request_dto import \
        SetInstitutionAIConfigRequestDTO

from src.code_assistant.application.usecases.institution_usecases.\
        set_institution_ai_config_usecase import SetInstitutionAIConfigUsecase
from src.code_assistant.domain.entities.institution_ai_config import \
        InstitutionAIConfig
from src.code_assistant.domain.exceptions import InvalidAIConfig
from src.code_assistant.infrastructure.ai.config_cipher import ConfigCipher


class TestSetInstitutionAIConfigUsecase(unittest.IsolatedAsyncioTestCase):
    def setUp(self):
        self.cipher = ConfigCipher(Fernet.generate_key())
        self.repo = AsyncMock()
        self.validator = AsyncMock()


    def _usecase(self):
        return SetInstitutionAIConfigUsecase(
                config_repository=self.repo, cipher=self.cipher,
            validator=self.validator,
        )


    async def test_encrypts_key_before_upsert(self):
        plaintext_key = "sk-super-secret"
        self.repo.upsert_institution_ai_config.return_value = \
                InstitutionAIConfig(
                    institution_id=1, provider="openai", model="gpt-4o-mini",
                api_key_encrypted="unused-by-this-assertion",
            )
        request = SetInstitutionAIConfigRequestDTO(
                institution_id=1, provider="openai", model="gpt-4o-mini",
            api_key=plaintext_key,
        )
        await self._usecase().execute(request)
        stored = self.repo.upsert_institution_ai_config.call_args.kwargs[
                "api_key_encrypted"
        ]
        self.assertNotEqual(stored, plaintext_key)
        self.assertEqual(self.cipher.decrypt(stored), plaintext_key)
    

    async def test_response_excludes_key(self):
        self.repo.upsert_institution_ai_config.return_value = \
                InstitutionAIConfig(
                    institution_id=1, provider="anthropic", model="claude-x",
                api_key_encrypted="enc",
            )
        request = SetInstitutionAIConfigRequestDTO(
                institution_id=1, provider="anthropic", model="claude-x",
            api_key="sk-x",
        )
        response = await self._usecase().execute(request)
        self.assertEqual(response.provider, "anthropic")
        self.assertEqual(response.model, "claude-x")
        self.assertTrue(response.configured)
        self.assertFalse(hasattr(response, "api_key"))
        self.assertFalse(hasattr(response, "_api_key"))
    

    async def test_invalid_credentials_abort_before_upsert(self):
        self.validator.validate.side_effect = InvalidAIConfig("bad key")
        request = SetInstitutionAIConfigRequestDTO(
                institution_id=1, provider="openai", model="gpt-4o-mini",
            api_key="sk-bad",
        )
        with self.assertRaises(InvalidAIConfig):
            await self._usecase().execute(request)
        self.repo.upsert_institution_ai_config.assert_not_called()