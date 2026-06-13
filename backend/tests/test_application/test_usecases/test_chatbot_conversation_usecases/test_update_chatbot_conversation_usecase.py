import unittest
from datetime import datetime
from unittest.mock import AsyncMock

from src.code_assistant.application.usecases.chatbot_conversation_usecases.\
      update_chatbot_conversation_usecase import UpdateChatbotConversationUsecase
from src.code_assistant.application.dtos.requests.\
    chatbot_conversation_request_dtos.update_chatbot_conversation_request_dto \
        import UpdateChatbotConversationRequestDTO
from src.code_assistant.application.interfaces.tutor_interface import (
    HintRequest, HintResult, ITutor,
)
from src.code_assistant.domain.entities.exercise import Exercise
from src.code_assistant.domain.entities.chatbot_conversation import \
    ChatbotConversation
from src.code_assistant.domain.entities.chatbot_conversation_message import \
    ChatbotConversationMessage
from src.code_assistant.domain.entities.programming_language import ProgrammingLanguage


class _StubTutor(ITutor):
    def __init__(self):
        self.received: HintRequest | None = None
    

    async def give_hint(self, request: HintRequest) -> HintRequest:
        self.received = request
        return HintResult(outcome="ANSWERED", message="use enumerate")
    

class TestUpdateChatbotConversationUsecase(unittest.IsolatedAsyncioTestCase):
    async def test_feeds_prior_turns_as_history_and_appends_new_turns(self):
        exercise = Exercise(
            exercise_id=7, exercise_given="Sum a list.", course_id=1, title="Exercise", programming_language=ProgrammingLanguage.PYTHON.value, unit_tests="", created_at=datetime(2026, 1, 1), max_grade=100.0, difficulty_level_id=1,
            programming_concepts=frozenset(),
        )

        exercise_repository = AsyncMock()
        exercise_repository.find_one_exercise.return_value = exercise

        existing_conversation = ChatbotConversation(
            chatbot_conversation_id=42,
            chatbot_conversation_messages=[
                ChatbotConversationMessage(role="user", content="how do I start?"),
                ChatbotConversationMessage(role="assistant", content="think about a loop")
            ],
        )

        conversation_repository = AsyncMock()
        conversation_repository.find_one_chatbot_conversation.return_value = existing_conversation
        conversation_repository.update_chatbot_conversation.return_value = \
            ChatbotConversation(chatbot_conversation_id=42, chatbot_conversation_messages=[])
        
        tutor = _StubTutor()
        usecase = UpdateChatbotConversationUsecase(
            tutor=tutor,
            chatbot_conversation_repository=conversation_repository,
            exercise_repository=exercise_repository,
        )

        request = UpdateChatbotConversationRequestDTO(
            chatbot_conversation_id=42, exercise_id=7, student_id=3,
            student_query="what next?", student_code="for x in nums:",
        )
        await usecase.execute(request)

        assert tutor.received is not None

        self.assertEqual(
            [(m.role, m.content) for m in tutor.received.history],
            [("user", "how do I start?"), ("assistant", "think about a loop")],
        )
        self.assertEqual(tutor.received.student_query, "what next?")

        # only the new messages are appended to the existing conversation
        call = conversation_repository.update_chatbot_conversation.call_args
        self.assertEqual(call.kwargs["chatbot_conversation_id"], 42)
        appended = call.kwargs["conversation_messages"]
        self.assertEqual([m.role for m in appended], ["user", "assistant"])
        self.assertEqual(appended[1].content, "use enumerate")
