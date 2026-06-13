from typing import Annotated, Union
from fastapi import APIRouter, Cookie, Depends, HTTPException
from redis.asyncio import Redis
from src.code_assistant.infrastructure.cache_db.redis_db_singleton import get_redis_db
from sqlalchemy.ext.asyncio import AsyncSession

from src.code_assistant.domain.entities.permission import Permission
from src.code_assistant.infrastructure.db_config import get_db
from src.code_assistant.infrastructure.fastapi.routes.authentication_routes \
    import get_session, get_user_permissions

# DTOs
from src.code_assistant.application.dtos.requests.role_request_dtos import (
    find_one_role_request_dto, create_role_request_dto,
    update_role_request_dto, delete_role_request_dto,
    find_all_role_request_dto
)

# Usecases
from src.code_assistant.application.usecases.role_usecases import (
    find_one_role_usecase, find_all_role_usecase, create_role_usecase,
    update_role_usecase, delete_role_usecase
)

# Repositories
from src.code_assistant.infrastructure.repositories.\
    sqlalchemy_postgresql_repository.role_repository import \
        RoleRepository

# Schemas
from src.code_assistant.infrastructure.fastapi.schemas.role import (
    RoleResponse, RoleDeletedResponse
)

# Body Parameters Model
from src.code_assistant.infrastructure.fastapi.body_parameter_models import \
    RoleRequest

# Exceptions
from src.code_assistant.domain.exceptions import (
    AlreadyExists, NoRecordFound, Unauthorized
)


router = APIRouter()


@router.get("/{role_id}", response_model=RoleResponse)
async def find_one_role(
        role_id: int,
        id: Annotated[Union[str, None], Cookie()] = None,
        db: AsyncSession = Depends(get_db),
        redis_db: Redis = Depends(get_redis_db),
    ):

    try:
        current_user = await get_session(id, redis_db)

        user_permissions = get_user_permissions(current_user)

        if Permission.MANAGE_ROLES not in user_permissions:
            raise Unauthorized

        usecase = find_one_role_usecase.FindOneRoleUsecase(RoleRepository(db))

        request_dto = find_one_role_request_dto.FindOneRoleRequestDTO(
            role_id=role_id,
            institution_id=int(current_user['institution']['institutionId']),
        )

        response_dto = await usecase.execute(request_dto)
        return RoleResponse.model_validate(response_dto)

    except Unauthorized:
        raise HTTPException(status_code=401, detail="Unauthorized")
    except NoRecordFound as error:
        raise HTTPException(status_code=404, detail=str(error))


@router.get("/all/", response_model=list[RoleResponse])
async def find_all_roles(
        id: Annotated[Union[str, None], Cookie()] = None,
        db: AsyncSession = Depends(get_db),
        redis_db: Redis = Depends(get_redis_db),
    ):

    try:
        current_user = await get_session(id, redis_db)

        target_institution_id = current_user['institution']['institutionId']

        user_permissions = get_user_permissions(current_user)

        if Permission.MANAGE_ROLES not in user_permissions:
            raise Unauthorized

        usecase = find_all_role_usecase.FindAllRoleUsecase(RoleRepository(db))

        request_dto = find_all_role_request_dto.FindAllRoleRequestDTO(
            target_institution_id=target_institution_id
        )

        response_dto = await usecase.execute(request_dto)
        return [
            RoleResponse.model_validate(role)
            for role in response_dto.all_roles
        ]

    except Unauthorized:
        raise HTTPException(status_code=401, detail="Unauthorized")
    except NoRecordFound as error:
        raise HTTPException(status_code=404, detail=str(error))


@router.post("", response_model=RoleResponse)
async def create_role(
        role: RoleRequest,
        id: Annotated[Union[str, None], Cookie()] = None,
        db: AsyncSession = Depends(get_db),
        redis_db: Redis = Depends(get_redis_db),
    ):

    try:
        current_user = await get_session(id, redis_db)

        target_institution_id = current_user['institution']['institutionId']

        user_permissions = get_user_permissions(current_user)

        if Permission.MANAGE_ROLES not in user_permissions:
            raise Unauthorized

        usecase = create_role_usecase.CreateRoleUsecase(RoleRepository(db))

        request_dto = create_role_request_dto.CreateRoleRequestDTO(
            institution_id=target_institution_id,
            name=role.name,
            permissions=[Permission(p.name) for p in role.permissions]
        )

        response_dto = await usecase.execute(request_dto)
        return RoleResponse.model_validate(response_dto)

    except Unauthorized:
        raise HTTPException(status_code=401, detail="Unauthorized")
    except NoRecordFound as error:
        raise HTTPException(status_code=404, detail=str(error))
    except AlreadyExists as error:
        raise HTTPException(status_code=409, detail=str(error))


@router.put("/{role_id}", response_model=RoleResponse)
async def update_role(
        role_id: int,
        role: RoleRequest,
        id: Annotated[Union[str, None], Cookie()] = None,
        db: AsyncSession = Depends(get_db),
        redis_db: Redis = Depends(get_redis_db),
    ):

    try:
        current_user = await get_session(id, redis_db)

        user_permissions = get_user_permissions(current_user)

        if Permission.MANAGE_ROLES not in user_permissions:
            raise Unauthorized

        usecase = update_role_usecase.UpdateRoleUsecase(RoleRepository(db))

        request_dto = update_role_request_dto.UpdateRoleRequestDTO(
            role_id=role_id,
            institution_id=int(current_user['institution']['institutionId']),
            name=role.name,
            permissions=[Permission(p.name) for p in role.permissions]
        )

        response_dto = await usecase.execute(request_dto)
        return RoleResponse.model_validate(response_dto)

    except Unauthorized:
        raise HTTPException(status_code=401, detail="Unauthorized")
    except NoRecordFound as error:
        raise HTTPException(status_code=404, detail=str(error))


@router.delete("/{role_id}", response_model=RoleDeletedResponse)
async def delete_role(
        role_id: int,
        id: Annotated[Union[str, None], Cookie()] = None,
        db: AsyncSession = Depends(get_db),
        redis_db: Redis = Depends(get_redis_db),
    ):

    try:
        current_user = await get_session(id, redis_db)

        user_permissions = get_user_permissions(current_user)

        if Permission.MANAGE_ROLES not in user_permissions:
            raise Unauthorized

        usecase = delete_role_usecase.DeleteRoleUsecase(RoleRepository(db))

        request_dto = delete_role_request_dto.DeleteRoleRequestDTO(
            role_id=role_id,
            institution_id=int(current_user['institution']['institutionId']),
        )

        response_dto = await usecase.execute(request_dto)
        return RoleDeletedResponse.model_validate(response_dto)

    except Unauthorized:
        raise HTTPException(status_code=401, detail="Unauthorized")
    except NoRecordFound as error:
        raise HTTPException(status_code=404, detail=str(error))
