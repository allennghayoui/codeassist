from __future__ import annotations

from pydantic_ai.models import Model
from pydantic_ai.models.anthropic import AnthropicModel
from pydantic_ai.models.openai import OpenAIChatModel
from pydantic_ai.providers.anthropic import AnthropicProvider
from pydantic_ai.providers.openai import OpenAIProvider

from src.code_assistant.domain.exceptions import UnsupportedAIProvider


class ModelFactory:

    @staticmethod
    def build_model(provider: str, model: str, api_key: str) -> Model:
        if provider == "openai":
            return OpenAIChatModel(
                model, provider=OpenAIProvider(api_key=api_key)
            )
        elif provider == "anthropic":
            return AnthropicModel(
                model, provider=AnthropicProvider(api_key=api_key)
            )
        else:
            raise UnsupportedAIProvider(
                f"AI provider '{provider}' is not supported."
            )