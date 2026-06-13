from abc import ABC, abstractmethod
from typing import List

from src.code_assistant.domain.entities.education_level import EducationLevel


class IEducationLevelRepository(ABC):

    @abstractmethod
    async def find_all_education_levels(self, institution_id: int
        ) -> List[EducationLevel]:
        ...


    @abstractmethod
    async def create_education_level(self, institution_id: int, name: str
        ) -> EducationLevel:
        ...


    @abstractmethod
    async def update_education_level(self, education_level_id: int,
            institution_id: int, name: str
        ) -> EducationLevel | None:
        ...


    @abstractmethod
    async def delete_education_level(self, education_level_id: int,
            institution_id: int) -> int:
        ...
