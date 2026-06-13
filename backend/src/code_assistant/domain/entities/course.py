from datetime import datetime
from typing import List

from src.code_assistant.domain.entities.account import Account
from src.code_assistant.domain.entities.lecture import Lecture
from src.code_assistant.domain.entities.exercise import Exercise

from src.code_assistant.domain.exceptions import MissingInformation


class Course:

    def __init__(self, course_id: int, title: str, description: str,
            created_at: datetime, instructor: Account,
            students: List[Account] | None = None,
            lectures: List[Lecture] | None = None,
            exercises: List[Exercise] | None = None,
            student_emails: List[str] | None = None
        ):

        missing = [
            name for name, value in (
                ("course_id", course_id),
                ("title", title),
                ("description", description),
                ("created_at", created_at),
                ("instructor", instructor),
            ) if value is None
        ]
        if missing:
            raise MissingInformation(
                "Course missing required field(s): " + ", ".join(missing)
            )

        self._course_id = course_id
        self._title = title
        self._description = description
        self._created_at = created_at
        self._instructor = instructor
        self._students = students or []
        self._lectures = lectures or []
        self._exercises = exercises or []
        self._student_emails = student_emails


    @property
    def course_id(self) -> int:
        return self._course_id


    @property
    def title(self) -> str:
        return self._title
    @title.setter
    def title(self, new_title: str):
        self._title = new_title


    @property
    def description(self) -> str:
        return self._description
    @description.setter
    def description(self, new_description: str):
        self._description = new_description


    @property
    def created_at(self) -> datetime:
        return self._created_at


    @property
    def students(self) -> List[Account]:
        return self._students
    @students.setter
    def students(self, new_students: List[Account]):
        self._students = new_students or []


    @property
    def instructor(self) -> Account:
        return self._instructor
    @instructor.setter
    def instructor(self, new_instructor: Account):
        self._instructor = new_instructor


    @property
    def lectures(self) -> List[Lecture]:
        return self._lectures
    @lectures.setter
    def lectures(self, new_lectures: List[Lecture]):
        self._lectures = new_lectures or []


    @property
    def exercises(self) -> List[Exercise]:
        return self._exercises
    @exercises.setter
    def exercises(self, new_exercises: List[Exercise]):
        self._exercises = new_exercises or []


    @property
    def student_emails(self) -> List[str] | None:
        return self._student_emails
    @student_emails.setter
    def student_emails(self, new_student_emails: List[str]):
        self._student_emails = new_student_emails
