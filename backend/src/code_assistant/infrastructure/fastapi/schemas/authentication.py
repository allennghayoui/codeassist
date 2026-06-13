from __future__ import annotations

from datetime import date

from src.code_assistant.infrastructure.fastapi.schemas.base import CamelModel
from src.code_assistant.infrastructure.fastapi.schemas.institution import \
    InstitutionResponse
from src.code_assistant.infrastructure.fastapi.schemas.role import RoleResponse
from src.code_assistant.infrastructure.fastapi.schemas.education_level import EducationLevelResponse


class LoginAccountResponse(CamelModel):
    account_id: int
    first_name: str
    last_name: str
    email: str
    date_of_birth: date
    institution: InstitutionResponse
    role: RoleResponse
    education_level: EducationLevelResponse
    profile_picture_uri: str | None = None
    profile_biography: str | None = None
    password_reset_required: bool
