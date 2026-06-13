from typing import Annotated, Union
from datetime import date, datetime, timezone
from asyncpg.exceptions import UniqueViolationError
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.exc import IntegrityError

from fastapi import APIRouter, Cookie, Depends, File, HTTPException, UploadFile
from redis.asyncio import Redis
from src.code_assistant.infrastructure.cache_db.redis_db_singleton import get_redis_db


from src.code_assistant.domain.entities.permission import Permission
from src.code_assistant.infrastructure.db_config import get_db
from src.code_assistant.infrastructure.fastapi.routes.authentication_routes \
    import get_session, get_user_permissions, update_session_account

# DTOs
from src.code_assistant.application.dtos.requests.account_request_dtos import (
    find_one_account_request_dto, create_account_request_dto,
    update_account_request_dto, delete_account_request_dto,
    find_all_account_request_dto
)

# Usecases
from src.code_assistant.application.usecases.account_usecases import (
    find_one_account_usecase, find_all_account_usecase,
    create_account_usecase, update_account_usecase,
    delete_account_usecase
)

# Repositories
from src.code_assistant.infrastructure.repositories.\
    sqlalchemy_postgresql_repository.account_repository import AccountRepository

# Pagination + Schemas
from src.code_assistant.adapters.utils.pagination import Pagination
from src.code_assistant.infrastructure.fastapi.schemas.account import (
    AccountResponse, AccountDeletedResponse, AccountPageResponse
)

# Body Parameters Model
from src.code_assistant.infrastructure.fastapi.body_parameter_models import \
    AccountRequest

# Password Hasher
from src.code_assistant.infrastructure.password_hasher import PasswordHasher

# Utils
from src.code_assistant.infrastructure.utils.parse_csv_to_dict import \
    parse_csv_to_dict

# Exceptions
from src.code_assistant.domain.exceptions import (
    AlreadyExists, NoRecordFound, Unauthorized
)

# Tenant isolation
from src.code_assistant.infrastructure.fastapi.tenant_guard import TenantGuard


router = APIRouter()


_FIND_ACCOUNT_PERMISSIONS = {
    Permission.MANAGE_USERS,
    Permission.MANAGE_COURSES,
    Permission.AUTHOR_COURSE,
}


@router.get("/by_id", response_model=AccountResponse)
async def find_one_account_by_id(
        targetAccountId: int | None = None,
        id: Annotated[Union[str, None], Cookie()] = None,
        db: AsyncSession = Depends(get_db),
        redis_db: Redis = Depends(get_redis_db),
    ):

    try:
        current_user = await get_session(id, redis_db)

        target_account_id = targetAccountId or current_user["accountId"]

        user_permissions = get_user_permissions(current_user)

        if not bool(user_permissions & _FIND_ACCOUNT_PERMISSIONS):
            raise Unauthorized

        usecase = find_one_account_usecase.FindOneAccountUsecase(
            AccountRepository(db)
        )

        request_dto = find_one_account_request_dto.FindOneAccountRequestDTO(
            account_id=target_account_id
        )

        response_dto = await usecase.execute(request_dto)
        TenantGuard.assert_same_institution(
            response_dto.institution.institution_id,
            current_user["institution"]["institutionId"],
        )
        return AccountResponse.model_validate(response_dto)

    except Unauthorized:
        raise HTTPException(status_code=401, detail="Unauthorized")
    except NoRecordFound as error:
        raise HTTPException(status_code=404, detail=str(error))



@router.get("/by_email", response_model=AccountResponse)
async def find_one_account_by_email(
        targetEmail: str | None = None,
        id: Annotated[Union[str, None], Cookie()] = None,
        db: AsyncSession = Depends(get_db),
        redis_db: Redis = Depends(get_redis_db),
    ):

    try:
        current_user = await get_session(id, redis_db)

        user_permissions = get_user_permissions(current_user)

        if not (user_permissions & _FIND_ACCOUNT_PERMISSIONS):
            raise Unauthorized

        usecase = find_one_account_usecase.FindOneAccountUsecase(
            AccountRepository(db)
        )

        request_dto = find_one_account_request_dto.FindOneAccountRequestDTO(
            target_email=targetEmail
        )

        response_dto = await usecase.execute(request_dto)
        TenantGuard.assert_same_institution(
            response_dto.institution.institution_id,
            current_user["institution"]["institutionId"],
        )
        return AccountResponse.model_validate(response_dto)

    except Unauthorized:
        raise HTTPException(status_code=401, detail="Unauthorized")
    except NoRecordFound as error:
        raise HTTPException(status_code=404, detail=str(error))


@router.post("/get_batch", response_model=list[AccountResponse])
async def find_account_batch(
        accountBatchCSVFile: Annotated[UploadFile, File(...)],
        id: Annotated[Union[str, None], Cookie()] = None,
        db: AsyncSession = Depends(get_db),
        redis_db: Redis = Depends(get_redis_db),
    ):

    try:
        current_user = await get_session(id, redis_db)

        user_permissions = get_user_permissions(current_user)

        if not bool(user_permissions & _FIND_ACCOUNT_PERMISSIONS):
            raise Unauthorized

        account_batch = []

        column_names = ["name", "email", "educationLevel", "role"]

        upper_case_columns = ["educationLevel", "role"]

        account_batch_information = parse_csv_to_dict(
            csv_file_content=accountBatchCSVFile.file,
            column_names=column_names,
            upper_case_columns=upper_case_columns
        )

        usecase = find_one_account_usecase.FindOneAccountUsecase(
            AccountRepository(db)
        )

        for account_information in account_batch_information:
            request_dto = find_one_account_request_dto.FindOneAccountRequestDTO(
                target_email=account_information["email"]
            )

            response_dto = await usecase.execute(request_dto)
            TenantGuard.assert_same_institution(
                response_dto.institution.institution_id,
                current_user["institution"]["institutionId"],
            )
            account_batch.append(AccountResponse.model_validate(response_dto))

        return account_batch

    except Unauthorized:
        raise HTTPException(status_code=401, detail="Unauthorized")
    except NoRecordFound as error:
        raise HTTPException(status_code=404, detail=str(error))


@router.get("/all", response_model=AccountPageResponse)
async def find_all_accounts(
        page: int,
        accountsPerPage: int = 10,
        leftEdge: int = 2,
        leftCurrent: int = 2,
        rightEdge: int = 2,
        rightCurrent: int = 2,
        sortId: str | None = None,
        sortDir: str | None = None,
        name: str | None = None,
        role: str | None = None,
        id: Annotated[Union[str, None], Cookie()] = None,
        db: AsyncSession = Depends(get_db),
        redis_db: Redis = Depends(get_redis_db),
    ):

    try:
        current_user = await get_session(id, redis_db)

        target_institution_id = int(current_user['institution']['institutionId'])

        user_permissions = get_user_permissions(current_user)

        if Permission.MANAGE_USERS not in user_permissions:
            raise Unauthorized

        usecase = find_all_account_usecase.FindAllAccountUsecase(
            AccountRepository(db)
        )

        request_dto = find_all_account_request_dto.FindAllAccountRequestDTO(
            target_institution_id=target_institution_id,
            page=page,
            accounts_per_page=accountsPerPage,
            left_edge=leftEdge,
            left_current=leftCurrent,
            right_edge=rightEdge,
            right_current=rightCurrent,
            sort_id=sortId,
            sort_direction=sortDir,
            name=name,
            role=role
        )

        response_dto = await usecase.execute(request_dto)
        pagination = Pagination()
        return AccountPageResponse(
            accounts=[
                AccountResponse.model_validate(account)
                for account in response_dto.paginated_accounts
            ],
            page_numbers=pagination.get_page_numbers(
                current_page=response_dto.page,
                total_records=response_dto.total_accounts,
                left_edge=response_dto.left_edge,
                left_current=response_dto.left_current,
                right_edge=response_dto.right_edge,
                right_current=response_dto.right_current,
                records_per_page=response_dto.accounts_per_page,
            ),
        )

    except Unauthorized:
        raise HTTPException(status_code=401, detail="Unauthorized")
    except NoRecordFound as error:
        raise HTTPException(status_code=404, detail=str(error))


@router.post("", response_model=AccountResponse)
async def create_account(
        account: AccountRequest,
        id: Annotated[Union[str, None], Cookie()] = None,
        db: AsyncSession = Depends(get_db),
        redis_db: Redis = Depends(get_redis_db),
    ):

    try:
        current_user = await get_session(id, redis_db)

        user_permissions = get_user_permissions(current_user)

        if Permission.MANAGE_USERS not in user_permissions:
            raise Unauthorized

        usecase = create_account_usecase.CreateAccountUsecase(
            account_repository=AccountRepository(db),
            password_hasher=PasswordHasher(),
        )

        if account.password is None:
            raise HTTPException(
                status_code=400,
                detail="Password is required to create an account"
            )

        request_dto = create_account_request_dto.CreateAccountRequestDTO(
            first_name=account.first_name,
            last_name=account.last_name,
            date_of_birth=date.fromisoformat(account.date_of_birth),
            email=account.email,
            password=account.password,
            created_at=datetime.fromisoformat(account.created_at),
            institution_id=int(current_user['institution']['institutionId']),
            education_level_name=account.education_level.name,
            role_name=account.role.name,
            password_reset_required=True
        )

        try:
            response_dto = await usecase.execute(request_dto)
        except IntegrityError as error:
            if isinstance(error.orig, UniqueViolationError):
                raise AlreadyExists(account.email)
            raise

        return AccountResponse.model_validate(response_dto)

    except Unauthorized:
        raise HTTPException(status_code=401, detail="Unauthorized")
    except NoRecordFound as error:
        raise HTTPException(status_code=404, detail=str(error))
    except AlreadyExists as error:
        raise HTTPException(status_code=409, detail=str(error))


@router.post("/add_batch", response_model=list[AccountResponse])
async def create_batch_account(
        accountBatchCSVFile: Annotated[UploadFile, File(...)],
        id: Annotated[Union[str, None], Cookie()] = None,
        db: AsyncSession = Depends(get_db),
        redis_db: Redis = Depends(get_redis_db),
    ):

    try:
        current_user = await get_session(id, redis_db)

        user_permissions = get_user_permissions(current_user)

        if Permission.MANAGE_USERS not in user_permissions:
            raise Unauthorized

        account_batch = []

        column_names = [
            "firstName", "lastName", "dateOfBirth", "email", "password",
            "educationLevel", "role"
        ]

        upper_case_columns = ["firstName", "lastName", "educationLevel", "role"]

        institution_id = current_user["institution"]["institutionId"]

        account_batch_information = parse_csv_to_dict(
            csv_file_content=accountBatchCSVFile.file,
            column_names=column_names,
            upper_case_columns=upper_case_columns
        )

        usecase = create_account_usecase.CreateAccountUsecase(
            account_repository=AccountRepository(db),
            password_hasher=PasswordHasher(),
        )

        for account_information in account_batch_information:
            date_format = "%m/%d/%Y"

            formatted_date_of_birth = datetime.strptime(
                account_information["dateOfBirth"],
                date_format
            ).date()

            created_at_time = datetime.now(timezone.utc)

            request_dto = create_account_request_dto.CreateAccountRequestDTO(
                first_name=account_information["firstName"],
                last_name=account_information["lastName"],
                date_of_birth=formatted_date_of_birth,
                email=account_information["email"],
                password=account_information["password"],
                password_reset_required=True,
                education_level_name=account_information["educationLevel"],
                role_name=account_information["role"],
                created_at=created_at_time,
                institution_id=institution_id,
            )

            response_dto = await usecase.execute(request_dto)
            account_batch.append(AccountResponse.model_validate(response_dto))

        return account_batch

    except Unauthorized:
        raise HTTPException(status_code=401, detail="Unauthorized")
    except NoRecordFound as error:
        raise HTTPException(status_code=404, detail=str(error))
    except AlreadyExists as error:
        raise HTTPException(status_code=409, detail=str(error))


@router.put("/{account_id}", response_model=AccountResponse)
async def update_account(
        account_id: int,
        account: AccountRequest,
        id: Annotated[Union[str, None], Cookie()] = None,
        db: AsyncSession = Depends(get_db),
        redis_db: Redis = Depends(get_redis_db),
    ):

    try:
        session_id = id
        current_user = await get_session(session_id, redis_db)

        user_permissions = get_user_permissions(current_user)

        if Permission.MANAGE_USERS not in user_permissions:
            raise Unauthorized

        repository = AccountRepository(db)

        existing_account = await find_one_account_usecase.\
            FindOneAccountUsecase(repository).execute(
                find_one_account_request_dto.FindOneAccountRequestDTO(
                    account_id=account_id
                )
            )
        TenantGuard.assert_same_institution(
            existing_account.institution.institution_id,
            current_user["institution"]["institutionId"],
        )

        usecase = update_account_usecase.UpdateAccountUsecase(repository)

        request_dto = update_account_request_dto.UpdateAccountRequestDTO(
            account_id=account_id,
            first_name=account.first_name,
            last_name=account.last_name,
            date_of_birth=date.fromisoformat(account.date_of_birth),
            email=account.email,
            profile_picture_uri=account.profile_picture_uri,
            profile_biography=account.profile_biography,
            created_at=datetime.fromisoformat(account.created_at),
            institution=current_user["institution"]["name"],
            education_level=account.education_level.name,
            role=account.role.name,
        )

        response_dto = await usecase.execute(request_dto)
        account_response = AccountResponse.model_validate(response_dto)
        result = account_response.model_dump(by_alias=True, mode="json")

        if result["accountId"] == current_user["accountId"]:
            await update_session_account(
                session_id=session_id,
                updated_account=result,
                redis_db=redis_db,
            )

        return account_response

    except Unauthorized:
        raise HTTPException(status_code=401, detail="Unauthorized")
    except NoRecordFound as error:
        raise HTTPException(status_code=404, detail=str(error))


@router.delete("/{account_id}", response_model=AccountDeletedResponse)
async def delete_account(
        account_id: int,
        id: Annotated[Union[str, None], Cookie()] = None,
        db: AsyncSession = Depends(get_db),
        redis_db: Redis = Depends(get_redis_db),
    ):

    try:
        current_user = await get_session(id, redis_db)

        user_permissions = get_user_permissions(current_user)

        if Permission.MANAGE_USERS not in user_permissions:
            raise Unauthorized

        repository = AccountRepository(db)

        existing_account = await find_one_account_usecase.\
            FindOneAccountUsecase(repository).execute(
                find_one_account_request_dto.FindOneAccountRequestDTO(
                    account_id=account_id
                )
            )
        TenantGuard.assert_same_institution(
            existing_account.institution.institution_id,
            current_user["institution"]["institutionId"],
        )

        usecase = delete_account_usecase.DeleteAccountUsecase(repository)

        request_dto = delete_account_request_dto.DeleteAccountRequestDTO(
            account_id=account_id
        )

        response_dto = await usecase.execute(request_dto)
        return AccountDeletedResponse.model_validate(response_dto)

    except Unauthorized:
        raise HTTPException(status_code=401, detail="Unauthorized")
    except NoRecordFound as error:
        raise HTTPException(status_code=404, detail=str(error))
