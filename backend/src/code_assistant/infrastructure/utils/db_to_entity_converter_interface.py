from abc import ABC, abstractmethod
from typing import Generic, TypeVar


T = TypeVar("T")
Y = TypeVar("Y")


class IDBToEntityConverter(ABC, Generic[T, Y]):

    @staticmethod
    @abstractmethod
    async def db_to_entity(db_model: T) -> Y:
        ...