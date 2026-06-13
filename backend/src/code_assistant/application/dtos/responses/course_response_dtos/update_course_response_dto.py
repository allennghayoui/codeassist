from typing import List
from datetime import datetime

from src.code_assistant.domain.entities.account import Account
from src.code_assistant.domain.entities.lecture import Lecture
from src.code_assistant.domain.entities.exercise import Exercise


class UpdateCourseResponseDTO:

    def __init__(self, course_id: int, title: str, description: str, 
            created_at: datetime, instructor: Account, students: List[Account],
            lectures: List[Lecture], exercises: List[Exercise],
            student_emails: List[str] | None = None
        ):
        
        self._course_id = course_id
        self._title = title
        self._description = description
        self._created_at = created_at
        self._instructor = instructor
        self._students = students
        self._lectures = lectures
        self._exercises = exercises
        self._student_emails = student_emails
    
    
    @property
    def course_id(self) -> int:
        return self._course_id
    
    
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
    def students(self) -> List[Account]:
        return self._students
    
    
    @property
    def instructor(self) -> Account:
        return self._instructor
    
    
    @property
    def lectures(self) -> List[Lecture]:
        return self._lectures
    
    
    @property
    def exercises(self) -> List[Exercise]:
        return self._exercises
    
    
    @property
    def student_emails(self) -> List[str] | None:
        return self._student_emails