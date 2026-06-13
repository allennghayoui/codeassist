from typing import List, Optional, Dict
from sqlalchemy import select, func
from sqlalchemy.ext.asyncio import AsyncSession

# Interfaces
from src.code_assistant.application.interfaces.repository_interfaces.\
    chatbot_conversation_repository_interface import IChatbotConversationRepository

# Domain Entities
from src.code_assistant.domain.entities.chatbot_conversation import \
    ChatbotConversation
from src.code_assistant.domain.entities.chatbot_conversation_message import \
    ChatbotConversationMessage

# DB Models
from src.code_assistant.infrastructure.db_config import (
    ChatbotConversationDBModel,
    ChatbotConversationMessageDBModel,
    AccountDBModel,
)

# DB To Entity Converter
from src.code_assistant.infrastructure.utils.db_to_entity_converters.\
    chatbot_conversation_db_to_entity_converter import \
        ChatbotConversationDBToEntityConverter

# Exceptions
from src.code_assistant.domain.exceptions import NoRecordFound


class ChatbotConversationRepository(IChatbotConversationRepository):

    def __init__(self, db: AsyncSession):
        self._db = db

    async def _next_position(self, chatbot_conversation_id: int) -> int:
        result = await self._db.execute(
            select(func.coalesce(
                func.max(ChatbotConversationMessageDBModel.position), -1
            )).filter(
                ChatbotConversationMessageDBModel.chatbot_conversation_id
                    == chatbot_conversation_id
            )
        )
        return result.scalar_one() + 1

    async def create_chatbot_conversation(self, student_id: int, exercise_id: int,
            conversation_messages: List[ChatbotConversationMessage]
        ) -> ChatbotConversation:

        try:
            result = await self._db.execute(
                select(AccountDBModel).filter_by(account_id=student_id)
            )
            existing_student = result.scalar_one_or_none()
            if existing_student is None:
                raise NoRecordFound("Student not found")

            chatbot_conversation = ChatbotConversationDBModel(
                exercise_id=exercise_id,
                student=existing_student,
            )
            self._db.add(chatbot_conversation)
            await self._db.flush()

            for position, message in enumerate(conversation_messages):
                self._db.add(ChatbotConversationMessageDBModel(
                    chatbot_conversation_id=
                        chatbot_conversation.chatbot_conversation_id,
                    role=message.role,
                    content=message.content,
                    position=position,
                ))

            await self._db.commit()
        except NoRecordFound:
            await self._db.rollback()
            raise 
        except Exception:
            await self._db.rollback()
            raise
        else:
            return await ChatbotConversationDBToEntityConverter.db_to_entity(
                chatbot_conversation
            )

    async def find_one_chatbot_conversation(self, exercise_id: int, student_id: int
        ) -> Optional[ChatbotConversation]:

        result = await self._db.execute(
            select(ChatbotConversationDBModel).filter_by(
                exercise_id=exercise_id, student_id=student_id
            )
        )
        chatbot_conversation = result.scalar_one_or_none()

        if chatbot_conversation is None:
            return None

        return await ChatbotConversationDBToEntityConverter.db_to_entity(
            chatbot_conversation
        )

    async def update_chatbot_conversation(self, chatbot_conversation_id: int,
            conversation_messages: List[ChatbotConversationMessage]
        ) -> ChatbotConversation:

        try:
            result = await self._db.execute(
                select(ChatbotConversationDBModel).filter_by(
                    chatbot_conversation_id=chatbot_conversation_id
                )
            )
            chatbot_conversation = result.scalar_one_or_none()
            if chatbot_conversation is None:
                raise NoRecordFound(
                    f"Chatbot conversation {chatbot_conversation_id} not found"
                )

            next_position = await self._next_position(chatbot_conversation_id)
            for offset, message in enumerate(conversation_messages):
                self._db.add(ChatbotConversationMessageDBModel(
                    chatbot_conversation_id=chatbot_conversation_id,
                    role=message.role,
                    content=message.content,
                    position=next_position + offset,
                ))

            await self._db.commit()
        except Exception:
            await self._db.rollback()
            raise
        else:
            return await ChatbotConversationDBToEntityConverter.db_to_entity(
                chatbot_conversation
            )

    async def delete_chatbot_conversation(
            self, student_id: int, exercise_id: int,
        ) -> int | None:

        try:
            result = await self._db.execute(
                select(ChatbotConversationDBModel).filter_by(
                    student_id=student_id,
                    exercise_id=exercise_id,
                )
            )
            chatbot_conversation = result.scalar_one_or_none()
            if chatbot_conversation is None:
                return None

            deleted_id = chatbot_conversation.chatbot_conversation_id

            await self._db.delete(chatbot_conversation)
            await self._db.commit()
        except Exception:
            await self._db.rollback()
            raise
        else:
            return deleted_id