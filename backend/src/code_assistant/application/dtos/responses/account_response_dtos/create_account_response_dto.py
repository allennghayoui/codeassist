from datetime import datetime, date

# Entities

from src.code_assistant.domain.entities.institution import Institution
from src.code_assistant.domain.entities.role import Role
from src.code_assistant.domain.entities.education_level import EducationLevel


class CreateAccountResponseDTO:
 
    def __init__(self, account_id: int, first_name: str, last_name: str,
            date_of_birth: date, email: str, created_at: datetime,
            institution: Institution, education_level: EducationLevel,
            role: Role, profile_picture_uri: str | None, profile_biography: str | None
        ):
        
        self._account_id = account_id
        self._first_name = first_name
        self._last_name = last_name
        self._date_of_birth = date_of_birth
        self._email = email
        self._created_at = created_at
        self._institution = institution
        self._education_level = education_level
        self._role = role
        self._profile_picture_uri = profile_picture_uri
        self._profile_biography = profile_biography
    
    
    @property
    def account_id(self) -> int:
        return self._account_id
    
    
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
    def created_at(self) -> datetime:
        return self._created_at
    
    
    @property
    def institution(self) -> Institution:
        return self._institution
    
    
    @property
    def education_level(self) -> EducationLevel:
        return self._education_level
    
    
    @property
    def role(self) -> Role:
        return self._role
    
    
    @property
    def profile_picture_uri(self) -> str | None:
        return self._profile_picture_uri
    
    
    @property
    def profile_biography(self) -> str | None:
        return self._profile_biography