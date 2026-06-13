# Entities
from src.code_assistant.domain.entities.chatbot_conversation_message import \
    ChatbotConversationMessage


class SendChatbotMessageResponseDTO:
    
    def __init__(self, student_id: int,
            chatbot_conversation_response_message: ChatbotConversationMessage
        ):
        
        self._student_id = student_id
        self._chatbot_conversation_response_message = \
            chatbot_conversation_response_message
    
    
    @property
    def student_id(self) -> int:
        return self._student_id
    
    
    @property
    def chatbot_conversation_response_message(self) -> ChatbotConversationMessage:
        return self._chatbot_conversation_response_message