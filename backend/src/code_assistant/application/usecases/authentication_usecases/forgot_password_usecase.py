import os
from uuid import uuid4
from dotenv import load_dotenv
from datetime import datetime, timezone
from hashlib import sha3_256

# Entities
from src.code_assistant.domain.entities.forgot_password_request import \
    ForgotPasswordRequest

# Interfaces
from src.code_assistant.application.interfaces.email_service_interface import \
    IEmailService
from src.code_assistant.application.interfaces.repository_interfaces.\
    account_repository_interface import IAccountRepository
from src.code_assistant.application.interfaces.usecase_interface import IUsecase
from src.code_assistant.application.interfaces.cache_repositories_interfaces.\
    forgot_password_cache_repository_interface import IForgotPasswordCacheRepository

# DTOs
from src.code_assistant.application.dtos.requests.authentication_request_dtos.\
    forgot_password_request_dto import ForgotPasswordRequestDTO


load_dotenv()


class ForgotPasswordUsecase(IUsecase[ForgotPasswordRequestDTO, None]):

    def __init__(self,
            forgot_password_cache_repository: IForgotPasswordCacheRepository,
            account_repository: IAccountRepository,
            email_service: IEmailService
        ):

        self._forgot_password_cache_repository = forgot_password_cache_repository
        self._account_repository = account_repository
        self._email_service = email_service


    async def execute(
            self, usecase_request: ForgotPasswordRequestDTO
        ) -> None:
        account = await self._account_repository.find_one_account_by_email(
            email=usecase_request.email
        )
        if account is None:
            return


        request_uuid = str(uuid4())

        stored_request_id = sha3_256(request_uuid.encode('utf-8')).hexdigest()

        forgot_password_request = ForgotPasswordRequest(
            request_id=stored_request_id,
            requested_at=datetime.now(timezone.utc),
            account_id=account.account_id
        )

        await self._forgot_password_cache_repository.insert_forgot_password_request(
            forgot_password_request
        )

        sender = os.getenv("GMAIL_USER")
        assert sender is not None, "GMAIL_USER env var must be set"

        self._email_service.send_email(
            sender=sender,
            recipient=account.email,
            body=(
                "You can reset your password by visiting the link below:\n\n"
                f"{os.getenv('CLIENT_URL')}/reset-password?token={request_uuid}\n"
            ),
            subject="Password Reset Link",
        )
