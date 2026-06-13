from abc import ABC, abstractmethod
from typing import Awaitable, List, Optional, Dict

from src.code_assistant.domain.entities.chatbot_conversation import \
    ChatbotConversation
from src.code_assistant.domain.entities.chatbot_conversation_message import \
    ChatbotConversationMessage


class IChatbotConversationRepository(ABC):
    
    @abstractmethod
    async def create_chatbot_conversation(self, student_id: int, exercise_id: int,
            conversation_messages: List[ChatbotConversationMessage]
        ) -> ChatbotConversation:

        ...
    
    
    @abstractmethod
    async def find_one_chatbot_conversation(self, exercise_id: int, student_id: int
        ) -> ChatbotConversation | None:
        
        ...
    
    
    @abstractmethod
    async def update_chatbot_conversation(self, chatbot_conversation_id: int,
            conversation_messages: List[ChatbotConversationMessage]
        ) -> Optional[ChatbotConversation]:
        
        ...
    
    
    @abstractmethod
    async def delete_chatbot_conversation(
            self, student_id: int, exercise_id: int,
        ) -> int | None:

        ...