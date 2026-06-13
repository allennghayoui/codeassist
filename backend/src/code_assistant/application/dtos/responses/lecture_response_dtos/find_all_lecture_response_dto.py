from typing import List

from src.code_assistant.domain.entities.lecture import Lecture


class FindAllLectureResponseDTO:

    def __init__(self, all_lectures: List[Lecture]):
        self._all_lectures = all_lectures
    
    
    @property
    def all_lectures(self) -> List[Lecture]:
        return self._all_lectures