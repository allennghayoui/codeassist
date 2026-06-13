class FindOneLectureRequestDTO:
    
    def __init__(self, lecture_id: int):
        self._lecture_id = lecture_id
    
    
    @property
    def lecture_id(self) -> int:
        return self._lecture_id