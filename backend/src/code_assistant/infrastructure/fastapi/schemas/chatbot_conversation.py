from __future__ import annotations

from src.code_assistant.infrastructure.fastapi.schemas.base import CamelModel


class ChatbotConversationMessageResponse(CamelModel):
    role: str
    content: str


class ChatbotConversationResponse(CamelModel):
    chatbot_conversation_id: int
    chatbot_conversation_messages: list[ChatbotConversationMessageResponse]


class ChatbotConversationDeletedResponse(CamelModel):
    student_id: int
    exercise_id: int


class TutorAvailabilityResponse(CamelModel):
    available: bool
