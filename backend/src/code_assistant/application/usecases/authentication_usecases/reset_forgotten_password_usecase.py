from hashlib import sha3_256
from datetime import datetime, timedelta, timezone

# Interfaces
from src.code_assistant.application.interfaces.cache_repositories_interfaces.\
    forgot_password_cache_repository_interface import IForgotPasswordCacheRepository
from src.code_assistant.application.interfaces.repository_interfaces.\
    account_repository_interface import IAccountRepository
from src.code_assistant.application.interfaces.usecase_interface import IUsecase
from src.code_assistant.application.interfaces.password_hasher_interface import \
    IPasswordHasher

# DTOs
from src.code_assistant.application.dtos.requests.authentication_request_dtos.\
    reset_forgotten_password_request_dto import ResetForgottenPasswordRequestDTO

# Exceptions
from src.code_assistant.domain.exceptions import (
    Unauthorized
)


class ResetForgottenPasswordUsecase(
        IUsecase[ResetForgottenPasswordRequestDTO, None]
    ):

    def __init__(self, account_repository: IAccountRepository,
            forgot_password_cache_repository: IForgotPasswordCacheRepository,
            password_hasher: IPasswordHasher
        ):

        self._account_repository = account_repository
        self._forgot_password_cache_repository = forgot_password_cache_repository
        self._password_hasher = password_hasher


    async def execute(
            self, usecase_request: ResetForgottenPasswordRequestDTO
        ) -> None:

        hashed_token = sha3_256(
            usecase_request.forgot_password_request_id.encode("utf-8")
        ).hexdigest()

        forgot_password_request = await self._forgot_password_cache_repository.\
            find_forgot_password_request(hashed_token)

        if (datetime.now(timezone.utc) >
            forgot_password_request.requested_at + timedelta(hours=12)):

            raise Unauthorized("The password reset token has expired")

        if hashed_token != forgot_password_request.request_id:
            raise Unauthorized

        new_hashed_password = self._password_hasher.hash_password(
            plain_password=usecase_request.new_password
        )

        await self._account_repository.reset_password(
            account_id=forgot_password_request.account_id,
            new_password=new_hashed_password
        )

        await self._forgot_password_cache_repository.delete_forgot_password_request(
            request_id=forgot_password_request.request_id
        )
