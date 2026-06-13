# Entities
from src.code_assistant.domain.entities.account import Account

# Interfaces
from src.code_assistant.application.interfaces.usecase_interface import IUsecase
from src.code_assistant.application.interfaces.repository_interfaces.\
    account_repository_interface import IAccountRepository
from src.code_assistant.application.interfaces.password_hasher_interface import \
    IPasswordHasher

# DTOs
from src.code_assistant.application.dtos.requests.authentication_request_dtos.\
    login_request_dto import LoginRequestDTO
from src.code_assistant.application.dtos.responses.authentication_response_dtos.\
    login_response_dto import LoginResponseDTO

# Exceptions
from src.code_assistant.domain.exceptions import (
    MissingInformation, Unauthorized
)


class LoginUsecase(IUsecase[LoginRequestDTO, LoginResponseDTO]):
    def __init__(self, account_repository: IAccountRepository,
            password_hasher: IPasswordHasher
        ):

        self._repository = account_repository
        self._password_hasher = password_hasher


    def _validate_credentials(self, account: Account, password: str) -> bool:
        return self._password_hasher.check_password(
            plain_password=password,
            hashed_password=account.hashed_password
        )


    async def execute(self, usecase_request: LoginRequestDTO) -> LoginResponseDTO:


        if not usecase_request:
            raise MissingInformation("Missing login information.")

        account = await self._repository.find_one_account_by_email(
            email=usecase_request.email
        )

        if account is None:
            raise Unauthorized

        if usecase_request.password is None:
            raise Unauthorized

        if not self._validate_credentials(account, usecase_request.password):
            raise Unauthorized

        return LoginResponseDTO(
            account_id=account.account_id,
            first_name=account.first_name,
            last_name=account.last_name,
            date_of_birth=account.date_of_birth,
            email=account.email,
            created_at=account.created_at,
            institution=account.institution,
            education_level=account.education_level,
            role=account.role,
            profile_picture_uri=account.profile_picture_uri,
            profile_biography=account.profile_biography,
            password_reset_required=account.password_reset_required
        )
