class FindOneChatbotConversationRequestDTO:
   
    def __init__(self, exercise_id: int, student_id: int):
        self._exercise_id = exercise_id
        self._student_id = student_id
    
    
    @property
    def exercise_id(self) -> int:
        return self._exercise_id
    
    
    @property
    def student_id(self) -> int:
        return self._student_id