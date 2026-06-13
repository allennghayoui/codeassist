from dataclasses import dataclass
from datetime import date, datetime

# Entities

@dataclass
class CreateAccountRequestDTO:

    def __init__(self, first_name: str, last_name: str, date_of_birth: date,
            email: str, password: str, password_reset_required: bool,
            created_at: datetime, institution_id: int, education_level_name: str,
            role_name: str
        ):

        self._first_name = first_name
        self._last_name = last_name
        self._date_of_birth = date_of_birth
        self._email = email
        self._password = password
        self._password_reset_required = password_reset_required
        self._created_at = created_at
        self._institution_id = institution_id
        self._education_level_name = education_level_name
        self._role_name = role_name


    @property
    def first_name(self) -> str:
        return self._first_name


    @property
    def last_name(self) -> str:
        return self._last_name


    @property
    def date_of_birth(self) -> date:
        return self._date_of_birth


    @property
    def email(self) -> str:
        return self._email


    @property
    def password(self) -> str:
        return self._password


    @property
    def password_reset_required(self) -> bool:
        return self._password_reset_required


    @property
    def created_at(self) -> datetime:
        return self._created_at


    @property
    def institution_id(self) -> int:
        return self._institution_id


    @property
    def education_level_name(self) -> str:
        return self._education_level_name


    @property
    def role_name(self) -> str:
        return self._role_name
