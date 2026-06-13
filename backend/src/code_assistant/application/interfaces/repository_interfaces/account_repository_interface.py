from abc import ABC, abstractmethod
from typing import Optional, List, Dict, Any
from datetime import datetime, date


from src.code_assistant.domain.entities.account import Account


class IAccountRepository(ABC):
    @abstractmethod
    async def create_account(self, first_name: str, last_name: str,
            date_of_birth: date, email: str, hashed_password: str,
            created_at: datetime, password_reset_required: bool,
            institution_id: int, education_level_name: str,
            role_name: str
        ) -> Account:
        ...


    @abstractmethod
    async def find_one_account_by_email(self, email: str) -> Account | None:
        ...


    @abstractmethod
    async def find_one_account_by_id(self,account_id: int) -> Optional[Account]:
        ...


    @abstractmethod
    async def reset_password(self, account_id: int, new_password: str) -> None:
        ...


    @abstractmethod
    async def find_all_accounts(
            self,
            institution_id: int,
            page: int,
            accounts_per_page: int,
            sort_id: str | None,
            sort_direction: str | None,
            filter_constraint: Dict[str, Any] | None = None,
        ) -> tuple[List[Account], int]:

        ...


    @abstractmethod
    async def update_account(self, account_id: int, first_name: str,
            last_name: str, date_of_birth: date, email: str,
            education_level: str, role: str, institution: str,
            profile_picture_uri: str | None = None, profile_biography: str | None = None
        ) -> Account | None:
        
        ...


    @abstractmethod
    async def delete_account(self, account_id: int) -> int:
        
        ...
