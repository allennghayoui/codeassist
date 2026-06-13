from datetime import date, datetime
from typing import List, TYPE_CHECKING

from src.code_assistant.domain.exceptions import (
    MissingInformation, UnchangedPasswordException
)


from src.code_assistant.domain.entities.institution import Institution
from src.code_assistant.domain.entities.education_level import EducationLevel
from src.code_assistant.domain.entities.role import Role
from src.code_assistant.domain.entities.exercise_solution import \
    ExerciseSolution
from src.code_assistant.domain.entities.chatbot_conversation import \
    ChatbotConversation

if TYPE_CHECKING:
    from src.code_assistant.domain.entities.course import Course


class Account:
    def __init__(self, account_id: int, first_name: str, last_name: str,
            date_of_birth: date, email: str, hashed_password: str,
            created_at: datetime, institution: Institution,
            education_level: EducationLevel, role: Role,
            password_reset_required: bool, profile_picture_uri: str | None = None,
            profile_biography: str | None = None,
            instructor_courses: List['Course'] | None = None,
            student_courses: List['Course'] | None = None,
            exercise_solutions: List[ExerciseSolution] | None = None,
            chatbot_conversations: List[ChatbotConversation] | None = None,
        ):

        missing = [
            name for name, value in (
                ("account_id", account_id),
                ("first_name", first_name),
                ("last_name", last_name),
                ("date_of_birth", date_of_birth),
                ("email", email),
                ("hashed_password", hashed_password),
                ("created_at", created_at),
                ("institution", institution),
                ("education_level", education_level),
                ("role", role),
                ("password_reset_required", password_reset_required),
            ) if value is None
        ]
        if missing:
            raise MissingInformation(
                "Account missing required field(s): " + ", ".join(missing)
            )

        self._account_id=account_id
        self._first_name=first_name
        self._last_name=last_name
        self._date_of_birth=date_of_birth
        self._email=email
        self._hashed_password=hashed_password
        self._profile_picture_uri=profile_picture_uri
        self._profile_biography=profile_biography
        self._created_at=created_at
        self._institution=institution
        self._education_level=education_level
        self._role=role
        self._instructor_courses=instructor_courses or []
        self._student_courses=student_courses or []
        self._exercise_solutions=exercise_solutions or []
        self._chatbot_conversations=chatbot_conversations or []
        self._password_reset_required = password_reset_required


    @property
    def account_id(self) -> int:
        return self._account_id


    @property
    def first_name(self) -> str:
        return self._first_name
    @first_name.setter
    def first_name(self, new_first_name: str):
        self._first_name = new_first_name


    @property
    def last_name(self) -> str:
        return self._last_name
    @last_name.setter
    def last_name(self, new_last_name: str):
        self._last_name = new_last_name


    @property
    def date_of_birth(self) -> date:
        return self._date_of_birth
    @date_of_birth.setter
    def date_of_birth(self, new_date_of_birth: date):
        self._date_of_birth = new_date_of_birth


    @property
    def email(self) -> str:
        return self._email


    @property
    def hashed_password(self) -> str:
        return self._hashed_password
    @hashed_password.setter
    def hashed_password(self, new_hashed_password: str):
        if (self._hashed_password == new_hashed_password):
            raise UnchangedPasswordException
        self._hashed_password = new_hashed_password


    @property
    def profile_picture_uri(self) -> str | None:
        return self._profile_picture_uri
    @profile_picture_uri.setter
    def profile_picture_uri(self, new_profile_picture_uri: str):
        self._profile_picture_uri = new_profile_picture_uri


    @property
    def profile_biography(self) -> str | None:
        return self._profile_biography
    @profile_biography.setter
    def profile_biography(self, new_profile_biography: str):
        self._profile_biography = new_profile_biography


    @property
    def created_at(self) -> datetime:
        return self._created_at

    @property
    def institution(self) -> Institution:
        return self._institution


    @property
    def education_level(self) -> EducationLevel:
        return self._education_level
    @education_level.setter
    def education_level(self, new_education_level: EducationLevel):
        self._education_level = new_education_level


    @property
    def role(self) -> Role:
        return self._role


    @property
    def password_reset_required(self) -> bool:
        return self._password_reset_required


    @property
    def instructor_courses(self) -> List['Course']:
        return self._instructor_courses
    @instructor_courses.setter
    def instructor_courses(self, new_instructor_courses: List['Course']):
        self._instructor_courses = new_instructor_courses or []


    @property
    def student_courses(self) -> List['Course']:
        return self._student_courses
    @student_courses.setter
    def student_courses(self, new_student_courses: List['Course']):
        self._student_courses = new_student_courses or []


    @property
    def exercise_solutions(self) -> List[ExerciseSolution]:
        return self._exercise_solutions
    @exercise_solutions.setter
    def exercise_solutions(self, new_exercise_solutions: List[ExerciseSolution]):
        self._exercise_solutions = new_exercise_solutions or []


    @property
    def chatbot_conversations(self) -> List[ChatbotConversation]:
        return self._chatbot_conversations
    @chatbot_conversations.setter
    def chatbot_conversations(self, new_chatbot_conversations: List[ChatbotConversation]):
        self._chatbot_conversations = new_chatbot_conversations or []
