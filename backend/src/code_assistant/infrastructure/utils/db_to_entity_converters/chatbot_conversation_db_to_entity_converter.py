# DB Model
from src.code_assistant.infrastructure.db_config import ChatbotConversationDBModel

# Domain Entity
from src.code_assistant.domain.entities.chatbot_conversation import \
    ChatbotConversation
from src.code_assistant.domain.entities.chatbot_conversation_message import \
    ChatbotConversationMessage

# DB To Entity Converter Interface
from src.code_assistant.infrastructure.utils.db_to_entity_converter_interface \
    import IDBToEntityConverter



class ChatbotConversationDBToEntityConverter(
        IDBToEntityConverter[ChatbotConversationDBModel, ChatbotConversation]
    ):

    @staticmethod
    async def db_to_entity(db_model: ChatbotConversationDBModel) \
        -> ChatbotConversation:
        message_rows = await db_model.awaitable_attrs.messages
        return ChatbotConversation(
            chatbot_conversation_id=db_model.chatbot_conversation_id,
            chatbot_conversation_messages=[
                ChatbotConversationMessage(role=m.role, content=m.content)
                for m in message_rows
            ]
        )
