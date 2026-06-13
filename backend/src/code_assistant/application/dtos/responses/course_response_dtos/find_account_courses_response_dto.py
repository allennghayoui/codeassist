from typing import List

from src.code_assistant.domain.entities.course import Course


class FindAccountCoursesResponseDTO:
    
    def __init__(self, all_courses: List[Course]):
        
        self._all_courses = all_courses
    
    
    @property
    def all_courses(self) -> List[Course]:
        return self._all_courses