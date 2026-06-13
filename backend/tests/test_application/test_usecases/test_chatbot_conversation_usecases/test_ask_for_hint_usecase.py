import unittest
from datetime import datetime
from unittest.mock import AsyncMock

from src.code_assistant.application.usecases.chatbot_conversation_usecases.\
    ask_for_hint_usecase import AskForHintUsecase
from src.code_assistant.application.dtos.requests.\
    chatbot_conversation_request_dtos.ask_for_hint_request_dto \
    import AskForHintRequestDTO 
from src.code_assistant.application.interfaces.tutor_interface import (
    HintRequest, HintResult, ITutor,
)
from src.code_assistant.domain.entities.exercise import Exercise
from src.code_assistant.domain.entities.programming_concept import ProgrammingConcept
from src.code_assistant.domain.entities.chatbot_conversation import ChatbotConversation
from src.code_assistant.domain.entities.programming_language import ProgrammingLanguage


class _StubTutor(ITutor):
    def __init__(self):
        self.received: HintRequest | None = None
    

    async def give_hint(self, request: HintRequest) -> HintResult:
        self.received = request
        return HintResult(
            outcome="ANSWERED", message="try a loop", suggested_concepts=["loop"]
        )


class TestAskForHintUsecase(unittest.IsolatedAsyncioTestCase):
    async def test_builds_hint_request_and_persists_both_turns(self):
        exercise = Exercise(
            exercise_id=7, course_id=1, title="Exercise", programming_language=ProgrammingLanguage.PYTHON.value, unit_tests="", created_at=datetime(2026, 1, 1), max_grade=100.0, difficulty_level_id=1,
            exercise_given="Sum a list.",
            programming_concepts=frozenset(
                {ProgrammingConcept(name="loops", institution_id=1)}
            ),
        )

        exercise_repository = AsyncMock()

        exercise_repository.find_one_exercise.return_value = exercise

        conversation_repository = AsyncMock()
        conversation_repository.create_chatbot_conversation.return_value = \
            ChatbotConversation(
                chatbot_conversation_id=99,
                chatbot_conversation_messages=[],
            )

        tutor = _StubTutor()
        usecase = AskForHintUsecase(
            tutor=tutor,
            chatbot_conversation_repository=conversation_repository,
            exercise_repository=exercise_repository,
        )

        request = AskForHintRequestDTO(
            student_id=3, exercise_id=7,
            student_code="x = 1",
            student_query="how do I start?",
        )

        response = await usecase.execute(request)

        assert tutor.received is not None

        self.assertEqual(tutor.received.exercise_given, "Sum a list.")
        self.assertEqual(tutor.received.programming_concepts, ["loops"])
        self.assertEqual(tutor.received.student_query, "how do I start?")

        # persisting user turn + the tutor's hint, in order
        _, kwargs = conversation_repository.create_chatbot_conversation.call_args
        messages = kwargs["conversation_messages"]
        self.assertEqual([m.role for m in messages], ["user", "assistant"])
        self.assertEqual(messages[1].content, "try a loop")
