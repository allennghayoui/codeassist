from abc import ABC, abstractmethod


class IAIConfigValidator(ABC):
    @abstractmethod
    async def validate(self, provider: str, model: str, api_key: str) -> None:
        ...