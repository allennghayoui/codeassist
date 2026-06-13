from abc import ABC, abstractmethod
from typing import TypeVar, Generic


T = TypeVar("T")
R = TypeVar("R")


class IUsecase(ABC, Generic[T, R]):

    @abstractmethod
    async def execute(self, usecase_request: T) -> R:
        ...
