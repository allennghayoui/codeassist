from __future__ import annotations

import logging

from pydantic_ai.exceptions import UsageLimitExceeded
from pydantic_ai.models import Model
from pydantic_ai.usage import RunUsage

from src.code_assistant.application.interfaces.tutor_interface import (
    HintRequest, HintResult, ITutor,
)
from src.code_assistant.infrastructure.ai.guards import (
    GuardDecision, OutputGuardDecision, GuardAgents
)
from src.code_assistant.infrastructure.ai.prompts.guard_prompts import GuardPrompts
from src.code_assistant.infrastructure.ai.prompts.hint_prompts import HintPrompts
from src.code_assistant.infrastructure.ai.hint_generator import HintGenerator
from src.code_assistant.infrastructure.ai.tutor_limits import TutorLimits


class PydanticAITutor(ITutor):

    _REFUSAL_MESSAGE = (
        "I can only help with this programming exercise, and I can't give you the "
        "full solution - but I'm happy to nudge you in the right direction. Tell me "
        "which step or concept you're stuck on."
    )

    _LEAK_REFUSAL_MESSAGE = (
        "I started to give away too much there. Let me hold the full answer back. - "
        "tell me which part you're stuck on and I'll point you toward the idea instead."
    )

    _LIMIT_MESSAGE = (
        "That request was a bit too large for me to process right now. Try asking "
        "about one specific step, and keep your question short."
    )


    def __init__(self, model: Model | str, limits: TutorLimits | None = None):
        self._input_guard = GuardAgents.build_input(model)
        self._generator = HintGenerator.build(model)
        self._output_guard = GuardAgents.build_output(model)
        self._limits = limits or TutorLimits()
        self._logger = logging.getLogger("code_assistant.tutor")


    @staticmethod
    def _is_allowed(decision: GuardDecision) -> bool:
        return decision.on_topic and not decision.requests_solution


    def _refusal(self) -> HintResult:
        return HintResult(outcome="REFUSED", message=self._REFUSAL_MESSAGE)


    def _apply_output_guard(self, generated: HintResult, decision: OutputGuardDecision) -> HintResult:
        if decision.reveals_solution:
            return HintResult(outcome="REFUSED", message=self._LEAK_REFUSAL_MESSAGE)

        return generated


    async def give_hint(self, request: HintRequest) -> HintResult:
        # One shared usage accumulator threaded through every run; one shared set
        # of per-run cost limits + model settings.
        usage = RunUsage()
        usage_limits = self._limits.usage_limits()
        model_settings = self._limits.model_settings()

        try:
            guard_result = await self._input_guard.run(
                GuardPrompts.build_input_prompt(request),
                usage=usage,
                usage_limits=usage_limits,
                model_settings=model_settings,
            )

            if not self._is_allowed(guard_result.output):
                self._log_call(
                    request, outcome="REFUSED", stage="input_guard",
                    reason=guard_result.output.reason, usage=usage,
                )
                return self._refusal()

            # Cap replayed history before building the generator prompt.
            trimmed_request = request.model_copy(update={
                "history": self._limits.trim_history(request.history)
            })

            generated = await self._generator.run(
                HintPrompts.build_user_prompt(trimmed_request),
                usage=usage,
                usage_limits=usage_limits,
                model_settings=model_settings,
            )
            hint = generated.output

            output_decision = await self._output_guard.run(
                GuardPrompts.build_output_prompt(request, hint.message),
                usage=usage,
                usage_limits=usage_limits,
                model_settings=model_settings,
            )

            final = self._apply_output_guard(hint, output_decision.output)
            leaked = output_decision.output.reveals_solution
            self._log_call(
                request, outcome=final.outcome,
                stage="output_guard_blocked" if leaked else "generated",
                reason=output_decision.output.reason if leaked else None,
                usage=usage,
            )
            return final

        except UsageLimitExceeded as error:
            self._logger.warning(
                "tutor usage limit exceeded: %s | %s",
                error, self._usage_summary(usage),
            )
            return HintResult(outcome="REFUSED", message=self._LIMIT_MESSAGE)


    def _log_call(self, request: HintRequest, *, outcome: str, stage: str,
            reason: str | None, usage: RunUsage
        ) -> None:
        self._logger.info(
            "tutor hint outcome=%s stage=%s reason=%s "
            "concepts=%d history=%d | %s",
            outcome, stage, reason,
            len(request.programming_concepts), len(request.history),
            self._usage_summary(usage),
        )


    @staticmethod
    def _usage_summary(usage: RunUsage) -> str:
        return (
            f"usage(in={usage.input_tokens} out={usage.output_tokens} "
            f"requests={usage.requests})"
        )
