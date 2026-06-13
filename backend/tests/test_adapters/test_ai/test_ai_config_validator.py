import unittest

from src.code_assistant.domain.exceptions import UnsupportedAIProvider
from src.code_assistant.infrastructure.ai.ai_config_validator import \
    AIConfigValidator


class TestAIConfigValidator(unittest.IsolatedAsyncioTestCase):

    async def test_unknown_provider_raises_unsupported(self):
        validator = AIConfigValidator()

        with self.assertRaises(UnsupportedAIProvider):
            await validator.validate("gemmini", "some-model", "sk-x")
