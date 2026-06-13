from abc import ABC, abstractmethod
from typing import List

from src.code_assistant.domain.entities.lecture import Lecture


class ILectureRepository(ABC):
    
    @abstractmethod
    async def create_lecture(self, name: str, lecture_slides_uri: str,
            course_id: int
        ) -> Lecture:
        ...
    
    
    @abstractmethod
    async def find_one_lecture(self, lecture_id: int) -> Lecture | None:
        ...
    
    
    @abstractmethod
    async def find_all_lectures(self, target_course_id: int
        ) -> List[Lecture]:
        ...
    
    
    @abstractmethod
    async def update_lecture(self, lecture_id: int, name: str,
            lecture_slides_uri: str
        ) -> Lecture | None:
        ...
    
    
    @abstractmethod
    async def delete_lecture(self, lecture_id: int) -> int:
        ...