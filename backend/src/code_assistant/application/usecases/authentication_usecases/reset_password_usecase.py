# Interfaces
from src.code_assistant.application.interfaces.usecase_interface import IUsecase
from src.code_assistant.application.interfaces.repository_interfaces.\
    account_repository_interface import IAccountRepository
from src.code_assistant.application.interfaces.password_hasher_interface import \
    IPasswordHasher

# DTOs
from src.code_assistant.application.dtos.requests.authentication_request_dtos.\
    reset_password_request_dto import ResetPasswordRequestDTO

# Exceptions
from src.code_assistant.domain.exceptions import (
    NoRecordFound, Unauthorized
)


class ResetPasswordUsecase(IUsecase[ResetPasswordRequestDTO, None]):

    def __init__(self, account_repository: IAccountRepository,
            password_hasher: IPasswordHasher
        ):

        self._repository = account_repository
        self._password_hasher = password_hasher


    async def execute(self, usecase_request: ResetPasswordRequestDTO) -> None:

        account = await self._repository.find_one_account_by_id(
            account_id=usecase_request.account_id
        )

        if account is None:
            raise NoRecordFound("Account not found.")

        if not self._password_hasher.check_password(
            plain_password=usecase_request.old_password,
            hashed_password=account.hashed_password
        ):
            raise Unauthorized

        new_hashed_password = self._password_hasher.hash_password(
            plain_password=usecase_request.new_password
        )

        await self._repository.reset_password(
            account_id=usecase_request.account_id,
            new_password=new_hashed_password
        )
