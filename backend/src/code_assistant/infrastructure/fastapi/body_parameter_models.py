from typing import List, Dict, Any
from datetime import datetime
from pydantic import EmailStr, AnyUrl

from src.code_assistant.infrastructure.fastapi.schemas.base import CamelModel
from src.code_assistant.domain.entities.programming_language import ProgrammingLanguage


class DifficultyLevelRequest(CamelModel):
    difficulty_level_id: int
    name: str


class SimulatorRequest(CamelModel):
    name: str
    app_code: str


class ProgrammingConceptRequest(CamelModel):
    name: str


class LectureRequest(CamelModel):
    name: str
    lecture_slides_uri: AnyUrl


class RunExerciseSolutionRequest(CamelModel):
    exercise_solution_content: str
    language: str = "python"


class SubmitExerciseSolutionRequest(CamelModel):
    exercise_solution_content: str


class ExerciseSolutionRequest(CamelModel):
    current_grade: float | None = None
    instructor_comments: str | None = None


class ProgrammingConceptFeedbackRequest(CamelModel):
    programming_concept_id: int
    difficulty: int


class ExerciseFeedbackRequest(CamelModel):
    exercise_feedback_comment: str
    programming_concept_feedbacks: List[ProgrammingConceptFeedbackRequest]


class StarterCodeRequest(CamelModel):
    code: str
    editable_lines: str | None = None


class ExerciseRequest(CamelModel):
    title: str
    programming_language: ProgrammingLanguage
    exercise_given: str
    unit_tests: str
    created_at: datetime | None = None
    deadline: str | None = None
    difficulty_level_id: int
    max_grade: float
    programming_concepts: List[str]
    proposed_solution: str | None = None
    simulator_id: int | None = None
    starter_code: StarterCodeRequest | None = None
    lecture_prerequisites_ids: List[int]
    exercise_prerequisites_ids: List[int]


class ChatbotConversationRequest(CamelModel):
    student_query: str
    student_code: str


class CreateCourseRequest(CamelModel):
    title: str
    description: str
    instructor_email: str
    student_emails: List[str] | None = None


class UpdateCourseRequest(CamelModel):
    title: str
    description: str
    created_at: str
    instructor_email: str
    student_emails: List[str] | None = None


class EducationLevelRequest(CamelModel):
    education_level_id: int | None = None
    name: str


class InstitutionRequest(CamelModel):
    institution_id: int | None = None
    name: str


class PermissionRequest(CamelModel):
    permission_id: int | None = None
    name: str


class RoleRequest(CamelModel):
    role_id: int | None = None
    name: str
    permissions: List[PermissionRequest] = []


class AccountRequest(CamelModel):
    first_name: str
    last_name: str
    date_of_birth: str
    email: EmailStr
    password: str | None = None
    created_at: str
    institution: InstitutionRequest
    education_level: EducationLevelRequest
    role: RoleRequest
    profile_biography: str | None = None
    profile_picture_uri: str | None = None


class AuthenticationRequest(CamelModel):
    email: EmailStr
    password: str


class ResetPasswordRequest(CamelModel):
    old_password: str
    new_password: str


class ForgotPasswordRequest(CamelModel):
    email: EmailStr


class ResetForgottenPasswordRequest(CamelModel):
    new_password: str


class SetInstitutionAIConfigRequest(CamelModel):
    provider: str
    model: str
    api_key: str



class SimulatorAuthorMessageBody(CamelModel):
    role: str
    content: str


class GenerateSimulatorCodeRequest(CamelModel):
    current_code: str
    instructor_message: str
    history: List[SimulatorAuthorMessageBody] = []
