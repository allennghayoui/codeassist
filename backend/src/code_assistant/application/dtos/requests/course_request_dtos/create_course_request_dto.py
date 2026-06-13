from typing import List
from datetime import datetime


class CreateCourseRequestDTO:
    
    def __init__(self, institution_id: int, title: str, description: str,
            instructor_email: str, student_emails: List[str] | None = None
        ):
        
        self._institution_id = institution_id
        self._title = title
        self._description = description
        self._instructor_email = instructor_email
        self._student_emails = student_emails
    
    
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
    def instructor_email(self) -> str:
        return self._instructor_email
    
    
    @property
    def student_emails(self) -> List[str] | None:
        return self._student_emails