from typing import List

# Entities
from src.code_assistant.domain.entities.chatbot_conversation_message import \
    ChatbotConversationMessage
from src.code_assistant.domain.entities.programming_concept import \
    ProgrammingConcept


class SendChatbotMessageRequestDTO:
    
    def __init__(self, student_id: int, student_code: str, exercise_given: str,
            programming_concepts: List[ProgrammingConcept], 
            student_query: ChatbotConversationMessage
        ):
        
        self._student_id=student_id
        self._student_code=student_code
        self._exercise_given=exercise_given
        self._programming_concepts = programming_concepts
        self._student_query= student_query
    
    
    @property
    def student_id(self) -> int:
        return self._student_id
    
    
    @property
    def student_code(self) -> str:
        return self._student_code
    
    
    @property
    def exercise_given(self) -> str:
        return self._exercise_given
    
    
    @property
    def programming_concepts(self) -> List[ProgrammingConcept]:
        return self._programming_concepts
    
    
    @property
    def student_query(self) -> ChatbotConversationMessage:
        return self._student_query