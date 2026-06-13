class UpdateChatbotConversationRequestDTO:
    
    def __init__(self, chatbot_conversation_id: int, exercise_id: int,
            student_id: int, student_query: str, student_code: str
        ):

        self._chatbot_conversation_id = chatbot_conversation_id
        self._exercise_id = exercise_id
        self._student_id = student_id
        self._student_query = student_query
        self._student_code = student_code


    @property
    def chatbot_conversation_id(self) -> int:
        return self._chatbot_conversation_id


    @property
    def exercise_id(self) -> int:
        return self._exercise_id


    @property
    def student_id(self) -> int:
        return self._student_id


    @property
    def student_query(self) -> str:
        return self._student_query


    @property
    def student_code(self) -> str:
        return self._student_code
