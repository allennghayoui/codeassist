from abc import ABC, abstractmethod
from typing import Awaitable, Optional, List, Dict
from datetime import datetime

from src.code_assistant.domain.entities.course import Course


class ICourseRepository(ABC):
    @abstractmethod
    async def create_course(self, institution_id: int, title: str,
            description: str, created_at: datetime, instructor_email: str,
            student_emails: List[str] | None = None
        ) -> Course:

        ...


    @abstractmethod
    async def find_one_course(self, course_id: int, institution_id: int
        ) -> Course | None:

        ...


    @abstractmethod
    async def find_account_courses(self, account_id: int, institution_id: int
        ) -> List[Course]:

        ...


    @abstractmethod
    async def find_institution_courses(
            self,
            institution_id: int,
            page: int,
            courses_per_page: int,
            sort_id: str | None = None,
            sort_direction: str | None = None,
            filter_constraint: Dict[str, object] | None = None,
        ) -> tuple[List[Course], int]:

        ...


    @abstractmethod
    async def update_course(self, course_id: int, institution_id: int, title: str, description: str,
            created_at: datetime, instructor_email: str,
            student_emails: List[str] | None = None,
        ) -> Optional[Course]:

        ...


    @abstractmethod
    async def delete_course(self, course_id: int, institution_id: int) -> int:

        ...
