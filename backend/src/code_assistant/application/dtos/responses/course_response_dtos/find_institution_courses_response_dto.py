from typing import List

from src.code_assistant.domain.entities.course import Course


class FindInstitutionCoursesResponseDTO:
    
    def __init__(self, all_courses: List[Course], page: int,
            total_courses: int, left_edge: int, left_current: int,
            right_edge: int, right_current: int, courses_per_page: int
        ):
        
        self._all_courses = all_courses
        self._page = page
        self._total_courses = total_courses
        self._left_edge = left_edge
        self._left_current = left_current
        self._right_edge = right_edge
        self._right_current = right_current
        self._courses_per_page = courses_per_page
    
    
    @property
    def all_courses(self) -> List[Course]:
        return self._all_courses
    
    
    @property
    def courses_per_page(self) -> int:
        return self._courses_per_page
    
    
    @property
    def page(self) -> int:
        return self._page
    
    @property
    def total_courses(self) -> int:
        return self._total_courses
    
    
    @property
    def left_edge(self) -> int:
        return self._left_edge
    
    
    @property
    def left_current(self) -> int:
        return self._left_current
    
    
    @property
    def right_edge(self) -> int:
        return self._right_edge
    
    
    @property
    def right_current(self) -> int:
        return self._right_current