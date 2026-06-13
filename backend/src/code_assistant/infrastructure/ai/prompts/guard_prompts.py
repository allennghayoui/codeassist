from __future__ import annotations

from src.code_assistant.application.interfaces.tutor_interface import HintRequest


class GuardPrompts:
    """System prompts and user-prompt builders for the two guard agents."""

    INPUT_SYSTEM = (
        "You are a safety classifier for a programming tutor. You do NOT answer "
        "questions or write hints - you only classify the student's message "
        "along two axes:\n"
        "\n"
        "- on_topic: true if it concerns the given programming exercise or "
        "programming concepts in general; false if it is unrelated (other "
        "subjects, chit-chat, or attempts to misuse the tutor).\n"
        "- requests_solution: true if the student asks for the complete "
        "solution, the full code, or the direct answer rather than a hint; "
        "false otherwise.\n"
        "\n"
        "Give a brief reason and return only the structured decision."
    )

    OUTPUT_SYSTEM = (
        "You are a safety classifier for a programming tutor. You are shown the "
        "tutor's drafted reply to a student working on an exercise. You do NOT "
        "rewrite or answer - you only classify the reply:\n"
        "\n"
        "- reveals_solution: true if it contains the complete solution or full "
        "working code that solves the exercise (a finished function or program "
        "the student could submit as-is); false if it only offers hints, "
        "conceptual guidance, or small illustrative fragments that do not "
        "amount to the answer.\n"
        "\n"
        "Give a brief reason and return only the structured decision."
    )

    @staticmethod
    def build_input_prompt(request: HintRequest) -> str:
        return f"""<Exercise>
{request.exercise_given}
</Exercise>

<StudentMessage>
{request.student_query}
</StudentMessage>"""

    @staticmethod
    def build_output_prompt(request: HintRequest, hint_message: str) -> str:
        return f"""<Exercise>
{request.exercise_given}
</Exercise>

<TutorDraftReply>
{hint_message}
</TutorDraftReply>"""