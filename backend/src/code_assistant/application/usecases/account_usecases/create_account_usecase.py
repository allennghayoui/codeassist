# Interfaces
from src.code_assistant.application.interfaces.usecase_interface import IUsecase
from src.code_assistant.application.interfaces.repository_interfaces.\
    account_repository_interface import IAccountRepository
from src.code_assistant.application.interfaces.password_hasher_interface import \
    IPasswordHasher

# DTOs
from src.code_assistant.application.dtos.requests.account_request_dtos.\
    create_account_request_dto import CreateAccountRequestDTO
from src.code_assistant.application.dtos.responses.account_response_dtos.\
    create_account_response_dto import CreateAccountResponseDTO

# Exceptions
from src.code_assistant.domain.exceptions import MissingInformation


class CreateAccountUsecase(
        IUsecase[CreateAccountRequestDTO, CreateAccountResponseDTO]
    ):

    def __init__(self,
            account_repository: IAccountRepository,
            password_hasher: IPasswordHasher
        ):

        self._repository = account_repository
        self._password_hasher = password_hasher


    async def execute(
            self, usecase_request: CreateAccountRequestDTO
        ) -> CreateAccountResponseDTO:

        if not usecase_request:
            raise MissingInformation(
                "Required information to insert an account is missing"
            )

        hashed_password = self._password_hasher.hash_password(
            usecase_request.password
        )

        account = await self._repository.create_account(
            first_name=usecase_request.first_name,
            last_name=usecase_request.last_name,
            date_of_birth=usecase_request.date_of_birth,
            email=usecase_request.email,
            hashed_password=hashed_password,
            created_at=usecase_request.created_at,
            institution_id=usecase_request.institution_id,
            education_level_name=usecase_request.education_level_name,
            role_name=usecase_request.role_name,
            password_reset_required=usecase_request.password_reset_required
        )

        return CreateAccountResponseDTO(
            account_id=account.account_id,
            first_name=account.first_name,
            last_name=account.last_name,
            date_of_birth=account.date_of_birth,
            email=account.email,
            profile_picture_uri=account.profile_picture_uri,
            profile_biography=account.profile_biography,
            created_at=account.created_at,
            institution=account.institution,
            education_level=account.education_level,
            role=account.role
        )
