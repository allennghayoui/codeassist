import os
import json
from redis.asyncio import Redis
from fastapi import APIRouter, Cookie, Depends, HTTPException
from fastapi.responses import JSONResponse
from uuid import uuid4
from typing import Annotated, Dict, Any, Union
from hashlib import sha3_256
from datetime import timedelta
from dotenv import load_dotenv
from sqlalchemy.ext.asyncio import AsyncSession

load_dotenv()

# Domain entities
from src.code_assistant.domain.entities.permission import Permission

# DB
from src.code_assistant.infrastructure.cache_db.redis_db_singleton import get_redis_db
from src.code_assistant.infrastructure.db_config import get_db

# DTOs
from src.code_assistant.application.dtos.requests.authentication_request_dtos.\
    login_request_dto import LoginRequestDTO
from src.code_assistant.application.dtos.requests.authentication_request_dtos.\
    reset_password_request_dto import ResetPasswordRequestDTO
from src.code_assistant.application.dtos.requests.authentication_request_dtos.\
    forgot_password_request_dto import ForgotPasswordRequestDTO
from src.code_assistant.application.dtos.requests.authentication_request_dtos.\
    reset_forgotten_password_request_dto import ResetForgottenPasswordRequestDTO

# Usecases
from src.code_assistant.application.usecases.authentication_usecases.\
    login_usecase import LoginUsecase
from src.code_assistant.application.usecases.authentication_usecases.\
    reset_password_usecase import ResetPasswordUsecase
from src.code_assistant.application.usecases.authentication_usecases.\
    forgot_password_usecase import ForgotPasswordUsecase
from src.code_assistant.application.usecases.authentication_usecases.\
    reset_forgotten_password_usecase import ResetForgottenPasswordUsecase

# Repositories
from src.code_assistant.infrastructure.repositories.\
    sqlalchemy_postgresql_repository.account_repository import AccountRepository
from src.code_assistant.infrastructure.repositories.redis_cache_repositories.\
    forgot_password_cache_repository import ForgotPasswordCacheRepository

# Schemas
from src.code_assistant.infrastructure.fastapi.schemas.authentication import \
    LoginAccountResponse

# Email Service
from src.code_assistant.infrastructure.gmail_email_service import GmailEmailService

# Password Encrypter
from src.code_assistant.infrastructure.password_hasher import PasswordHasher

# Body Parameters Model
from src.code_assistant.infrastructure.fastapi.body_parameter_models import (
    AuthenticationRequest, ForgotPasswordRequest, ResetForgottenPasswordRequest,
    ResetPasswordRequest
)

# Exceptions
from src.code_assistant.domain.exceptions import NoRecordFound, Unauthorized



router = APIRouter()


async def get_session(session_id: str | None, redis_db: Redis) -> Dict[str, Any]:

    if session_id is None:
        raise Unauthorized

    session_json = await redis_db.get(session_id)

    if session_json is None:
        raise Unauthorized

    session = json.loads(session_json)

    if session is None:
        raise Unauthorized

    return session

def get_user_permissions(session: Dict[str, Any]) -> set[Permission]:

    return {Permission(s) for s in session["permissions"]}


async def update_session_account(
        session_id: str | None,
        updated_account: Dict[str, Any],
        redis_db: Redis,
    ) -> None:
    # Validate the session exists first; raises Unauthorized if not.
    await get_session(session_id, redis_db)
    assert session_id is not None  # get_session raises Unauthorized when None

    session_data = json.dumps({
        'accountId': updated_account['accountId'],
        'firstName': updated_account['firstName'],
        'lastName': updated_account['lastName'],
        'email': updated_account['email'],
        'role': updated_account['role'],
        'institution': updated_account['institution'],
        'profilePictureUri': updated_account['profilePictureUri'],
        'educationLevel': updated_account['educationLevel'],
        'profileBiography': updated_account['profileBiography'],
        'passwordResetRequired': updated_account['passwordResetRequired'],
        'permissions': [
            p['name'] for p in updated_account['role']['permissions']
        ],
    })

    await redis_db.set(
        session_id,
        value=session_data,
        ex=timedelta(days=1),
    )


@router.post("/login")
async def login(
        authentication_body: AuthenticationRequest,
        db: AsyncSession = Depends(get_db),
        redis_db: Redis = Depends(get_redis_db),
    ):

    # Bound before the try so the `except Unauthorized` handler can read it
    # even if the redis lookup below were to fail first.
    recent_login_attempts = None

    try:
        recent_login_attempts = await redis_db.get(
            f'login_attempts:{authentication_body.email}'
        )

        if recent_login_attempts is not None and int(recent_login_attempts) >= 3:
            raise HTTPException(
                status_code=403,
                detail="Too many invalid login attempts. You can try again in 10 minutes."
            )

        login_usecase = LoginUsecase(
            account_repository=AccountRepository(db),
            password_hasher=PasswordHasher(),
        )

        request_dto = LoginRequestDTO(
            email=authentication_body.email,
            password=authentication_body.password
        )

        response_dto = await login_usecase.execute(request_dto)
        account = LoginAccountResponse.model_validate(response_dto).model_dump(
            by_alias=True, mode="json"
        )

        # Generate a unique ID and then hash it for 256 / 2 = 128  bits of entropy
        session_id = sha3_256(str(uuid4()).encode("utf-8")).hexdigest()

        session_data = json.dumps({
            "accountId": account['accountId'],
            'firstName': account['firstName'],
            'lastName': account['lastName'],
            'dateOfBirth': account['dateOfBirth'],
            'email': account['email'],
            'role': account['role'],
            'institution': account['institution'],
            'profilePictureUri': account['profilePictureUri'],
            'passwordResetRequired': account['passwordResetRequired'],
            'educationLevel': account['educationLevel'],
            'permissions': [
                p['name'] for p in account['role']['permissions']
            ],
        })

        await redis_db.set(
            session_id,
            value=session_data,
            ex=timedelta(days=1)
        )

        response = JSONResponse(
            content={
                "passwordResetRequired": account["passwordResetRequired"],
                # Flat list of permission strings; the frontend uses it to pick
                # the right post-login landing page.
                "permissions": [
                    p['name'] for p in account['role']['permissions']
                ],
            }
        )

        response.set_cookie(
            key="id",
            value=session_id,
            httponly=True,
            secure=True,
            samesite='lax'
        )

        return response

    except Unauthorized:
        if recent_login_attempts is None:
            await redis_db.set(
                f'login_attempts:{authentication_body.email}',
                value=1,
                ex=timedelta(minutes=10)
            )

            raise HTTPException(status_code=401, detail="Invalid Credentials")

        recent_login_attempts = int(recent_login_attempts)

        await redis_db.set(
            f'login_attempts:{authentication_body.email}',
            value=recent_login_attempts + 1,
            ex=await redis_db.ttl(f'login_attempts:{authentication_body.email}')
        )

        if recent_login_attempts >= 3:
            raise HTTPException(
                status_code=403,
                detail="Too many invalid login attempts. You can try again in 10 minutes"
            )
        raise HTTPException(status_code=401, detail="Invalid Credentials")


@router.get("/me")
async def me(
        id: Annotated[Union[str, None], Cookie()] = None,
        redis_db: Redis = Depends(get_redis_db),
    ):
    try:
        current_user = await get_session(id, redis_db)

        if current_user["passwordResetRequired"]:
            raise Unauthorized

        return JSONResponse(current_user)

    except Unauthorized:
        raise HTTPException(status_code=401, detail="Unauthorized")


@router.post("/logout")
async def logout(
        id: Annotated[Union[str, None], Cookie()] = None,
        redis_db: Redis = Depends(get_redis_db),
    ):
    try:
        await get_session(id, redis_db)
        assert id is not None  # get_session raises Unauthorized when None

        await redis_db.delete(id)

        return JSONResponse(content={"message": "Logged out successfully"})

    except Unauthorized:
        raise HTTPException(status_code=401, detail="Unauthorized")


@router.put('/reset_password')
async def reset_password(
        reset_password_body: ResetPasswordRequest,
        id: Annotated[Union[str, None], Cookie()] = None,
        db: AsyncSession = Depends(get_db),
        redis_db: Redis = Depends(get_redis_db),
    ):

    try:
        current_user = await get_session(id, redis_db)

        usecase = ResetPasswordUsecase(
            account_repository=AccountRepository(db),
            password_hasher=PasswordHasher(),
        )

        request_dto = ResetPasswordRequestDTO(
            account_id = current_user['accountId'],
            old_password=reset_password_body.old_password,
            new_password=reset_password_body.new_password
        )

        await usecase.execute(request_dto)

        return JSONResponse(content={"message": "Success"})
    except Unauthorized:
        raise HTTPException(status_code=401, detail="Unauthorized")


@router.put('/reset_forgotten_password')
async def reset_forgotten_password(
        token: str,
        reset_forgotten_password_request: ResetForgottenPasswordRequest,
        postgres_db: AsyncSession = Depends(get_db),
        redis_db: Redis = Depends(get_redis_db)
    ):

    try:
        usecase = ResetForgottenPasswordUsecase(
            account_repository=AccountRepository(postgres_db),
            forgot_password_cache_repository=ForgotPasswordCacheRepository(redis_db),
            password_hasher=PasswordHasher(),
        )

        request_dto = ResetForgottenPasswordRequestDTO(
            forgot_password_request_id=token,
            new_password=reset_forgotten_password_request.new_password
        )

        await usecase.execute(request_dto)

        return JSONResponse(content={"message": "Success"})
    except Unauthorized:
        raise HTTPException(status_code=401, detail="Unauthorized")


@router.post("/forgot_password")
async def forgot_password(
        forgot_password_request: ForgotPasswordRequest,
        postgres_db: AsyncSession = Depends(get_db),
        redis_db: Redis = Depends(get_redis_db)
    ):

    try:
        gmail_user = os.getenv("GMAIL_USER")
        gmail_password = os.getenv("GMAIL_PASSWORD")
        assert gmail_user is not None and gmail_password is not None, \
            "GMAIL_USER and GMAIL_PASSWORD env vars must be set"
        gmail_email_service = GmailEmailService(
            gmail_user=gmail_user,
            gmail_password=gmail_password
        )
        usecase = ForgotPasswordUsecase(
            account_repository=AccountRepository(postgres_db),
            forgot_password_cache_repository=ForgotPasswordCacheRepository(redis_db),
            email_service=gmail_email_service
        )

        request_dto = ForgotPasswordRequestDTO(
            email=forgot_password_request.email
        )

        await usecase.execute(request_dto)

        return JSONResponse(content={"message": "Success"})
    except Unauthorized:
        raise HTTPException(status_code=401, detail="Unauthorized")
    except NoRecordFound as error:
        raise HTTPException(status_code=404, detail=str(error))
