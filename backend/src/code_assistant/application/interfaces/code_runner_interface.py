from abc import ABC, abstractmethod
from typing import Any, Dict

from src.code_assistant.domain.entities.programming_language import ProgrammingLanguage


class ICodeRunner(ABC):

    @abstractmethod
    async def run_code(self, code: str, language: str = ProgrammingLanguage.PYTHON.value.lower()) -> Dict[str, Any]:
        
        ...
