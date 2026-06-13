class CreateLectureRequestDTO:
    
    def __init__(self, name: str, lecture_slides_uri: str, course_id: int):
        
        self._name = name
        self._lecture_slides_uri = lecture_slides_uri
        self._course_id = course_id
    
    
    @property
    def name(self) -> str:
        return self._name
    
    
    @property
    def lecture_slides_uri(self) -> str:
        return self._lecture_slides_uri
    
    
    @property
    def course_id(self) -> int:
        return self._course_id