from typing import List

# Entities
from src.code_assistant.domain.entities.chatbot_conversation_message import \
    ChatbotConversationMessage


class UpdateChatbotConversationResponseDTO:
    
    def __init__(self, chatbot_conversation_id: int,
            chatbot_conversation_messages: List[ChatbotConversationMessage]
        ):
        
        self._chatbot_conversation_id = chatbot_conversation_id
        self._chatbot_conversation_messages = chatbot_conversation_messages
    
    
    @property
    def chatbot_conversation_id(self) -> int:
        return self._chatbot_conversation_id
    
    
    @property
    def chatbot_conversation_messages(self) -> List[ChatbotConversationMessage]:
        return self._chatbot_conversation_messages