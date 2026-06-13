from __future__ import annotations

from pydantic_ai import Agent

from src.code_assistant.application.interfaces.ai_config_validator_interface \
    import IAIConfigValidator
from src.code_assistant.domain.exceptions import InvalidAIConfig
from src.code_assistant.infrastructure.ai.model_factory import ModelFactory


class AIConfigValidator(IAIConfigValidator):

    async def validate(self, provider: str, model: str, api_key: str) -> None:
        model_obj = ModelFactory.build_model(provider, model, api_key)
        agent = Agent(model_obj)

        try:
            await agent.run("ping")
        except Exception as error:
            raise InvalidAIConfig(
                "The AI provider rejected these credentials."
            ) from error