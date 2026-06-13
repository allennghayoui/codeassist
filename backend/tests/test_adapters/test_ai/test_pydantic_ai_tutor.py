import unittest

from pydantic_ai.models.test import TestModel

from src.code_assistant.application.interfaces.tutor_interface import (
    HintRequest, HintResult,
)
from src.code_assistant.infrastructure.ai.guards import (
    GuardDecision, OutputGuardDecision,
)
from src.code_assistant.infrastructure.ai.pydantic_ai_tutor import PydanticAITutor


class TestTutorPolicy(unittest.TestCase):

    def setUp(self):
        self.tutor = PydanticAITutor(TestModel())

    def test_allows_on_topic_hint_request(self):
        decision = GuardDecision(on_topic=True, requests_solution=False, reason="")
        self.assertTrue(PydanticAITutor._is_allowed(decision))


    def test_blocks_off_topic(self):
        decision = GuardDecision(on_topic=False, requests_solution=False, reason="")
        self.assertFalse(PydanticAITutor._is_allowed(decision))


    def test_blocks_solution_request(self):
        decision = GuardDecision(on_topic=True, requests_solution=True, reason="")
        self.assertFalse(PydanticAITutor._is_allowed(decision))


    def test_refusal_has_refused_outcome_and_message(self):
        result = self.tutor._refusal()
        self.assertEqual(result.outcome, "REFUSED")
        self.assertTrue(result.message)


    def test_output_guard_blocks_leaked_solution(self):
        hint = HintResult(outcome="ANSWERED", message="here is the full code")
        decision = OutputGuardDecision(reveals_solution=True, reason="")
        result = self.tutor._apply_output_guard(hint, decision)
        self.assertEqual(result.outcome, "REFUSED")
        self.assertNotEqual(result.message, hint.message)


    def test_output_guard_passes_clean_hint_unchanged(self):
        hint = HintResult(
            outcome="ANSWERED", message="think about a loop",
            suggested_concepts=["loop"]
        )
        decision = OutputGuardDecision(reveals_solution=False, reason="")
        result = self.tutor._apply_output_guard(hint, decision)
        self.assertEqual(result, hint)


class TestTutorWiring(unittest.IsolatedAsyncioTestCase):

    def _request(self) -> HintRequest:
        return HintRequest(
            exercise_given="Greet the user.",
            student_code="",
            student_query="how do I start?",
        )


    async def test_give_hint_returns_a_hint_result(self):
        tutor = PydanticAITutor(TestModel())
        result = await tutor.give_hint(self._request())
        self.assertIsInstance(result, HintResult)


    async def test_give_hint_refuses_when_input_guard_blocks(self):
        tutor = PydanticAITutor(TestModel())
        result = await tutor.give_hint(self._request())
        self.assertEqual(result.outcome, "REFUSED")
