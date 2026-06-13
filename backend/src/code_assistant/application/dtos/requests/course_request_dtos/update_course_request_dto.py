from typing import List
from datetime import datetime


class UpdateCourseRequestDTO:
    def __init__(self, course_id: int, institution_id: int, title: str,
            description: str, created_at: datetime, instructor_email: str,
            student_emails: List[str] | None = None
        ):
        self._course_id = course_id
        self._institution_id = institution_id
        self._title = title
        self._description = description
        self._created_at = created_at
        self._instructor_email = instructor_email
        self._student_emails = student_emails


    @property
    def course_id(self) -> int:
        return self._course_id


    @property
    def institution_id(self) -> int:
        return self._institution_id


    @property
    def title(self) -> str:
        return self._title


    @property
    def description(self) -> str:
        return self._description


    @property
    def created_at(self) -> datetime:
        return self._created_at


    @property
    def student_emails(self) -> List[str] | None:
        return self._student_emails


    @property
    def instructor_email(self) -> str:
        return self._instructor_email
