from typing import List

from src.code_assistant.domain.entities.chatbot_conversation_message import \
    ChatbotConversationMessage


class ChatbotConversation:
    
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
    @chatbot_conversation_messages.setter
    def chatbot_conversation_messages(self,
            new_chatbot_conversation_messages: List[ChatbotConversationMessage]
        ):
        
        self._chatbot_conversation_messages = new_chatbot_conversation_messages
