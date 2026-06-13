from src.code_assistant.domain.entities.lecture import Lecture


class CreateLectureResponseDTO:

    def __init__(self, lecture_id: int, name: str, lecture_slides_uri: str):
        
        self._lecture_id = lecture_id
        self._name = name
        self._lecture_slides_uri = lecture_slides_uri
    
    @property
    def lecture_id(self) -> int:
        return self._lecture_id
    
    
    @property
    def name(self) -> str:
        return self._name
    
    
    @property
    def lecture_slides_uri(self) -> str:
        return self._lecture_slides_uri