class DeleteChatbotConversationResponseDTO:
    
    def __init__(self, student_id: int, exercise_id: int):
        self._student_id = student_id
        self._exercise_id = exercise_id
    
    
    @property
    def student_id(self) -> int:
        return self._student_id
    
    
    @property
    def exercise_id(self) -> int:
        return self._exercise_id