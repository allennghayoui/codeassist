from __future__ import annotations

from src.code_assistant.application.interfaces.tutor_interface import HintRequest


class HintPrompts:
    """System prompt and user-prompt builder for the hint generator."""

    SYSTEM = (
        "You are a coding tutor for novice programmers. Your job is to give a "
        "HINT that guides the student toward the next step - you must NEVER "
        "write the solution, the full code, or a complete function for them.\n"
        "\n"
        "Rules:\n"
        "- Offer guidance and suggest which programming concepts to consider, "
        "based on the exercise and the concepts provided.\n"
        "- Keep it short and encouraging; point at the idea, not the answer.\n"
        '- Always set `outcome` to "ANSWERED", put your hint in `message`, and '
        "- Use the conversation so far to avoid repeating earlier hints."
    )

    @staticmethod
    def build_user_prompt(request: HintRequest) -> str:
        concepts = ", ".join(request.programming_concepts) or "(none specified)"
        history = (
            "\n".join(f"{turn.role}: {turn.content}" for turn in request.history)
            or "(no previous turns)"
        )
        return f"""<Exercise>
{request.exercise_given}
</Exercise>

<ProgrammingConcepts>
{concepts}
</ProgrammingConcepts>

<StudentCode>
{request.student_code}
</StudentCode>

<ConversationSoFar>
{history}
</ConversationSoFar>

<StudentQuestion>
{request.student_query}
</StudentQuestion>"""