from typing import Annotated, Union
from fastapi import APIRouter, Cookie, Depends, HTTPException
from redis.asyncio import Redis
from src.code_assistant.infrastructure.cache_db.redis_db_singleton import get_redis_db
from sqlalchemy.exc import IntegrityError
from sqlalchemy.ext.asyncio import AsyncSession

from src.code_assistant.domain.entities.permission import Permission
from src.code_assistant.infrastructure.db_config import get_db
from src.code_assistant.infrastructure.fastapi.routes.authentication_routes \
    import get_session, get_user_permissions

# Usecases
from src.code_assistant.application.usecases.education_level_usecases import (
    find_all_education_level_usecase, create_education_level_usecase,
    update_education_level_usecase, delete_education_level_usecase
)

# DTOs
from src.code_assistant.application.dtos.requests.education_level_request_dtos import (
    find_all_education_level_request_dto, create_education_level_request_dto,
    update_education_level_request_dto, delete_education_level_request_dto
)

# Repositories
from src.code_assistant.infrastructure.repositories.\
    sqlalchemy_postgresql_repository.education_level_repository import (
        EducationLevelRepository
    )

# Schemas
from src.code_assistant.infrastructure.fastapi.schemas.education_level import (
    EducationLevelResponse, EducationLevelDeletedResponse
)

# Body parameters
from src.code_assistant.infrastructure.fastapi.body_parameter_models import (
    EducationLevelRequest
)

# Exceptions
from src.code_assistant.domain.exceptions import (
    NoRecordFound, Unauthorized, AlreadyExists
)


router = APIRouter()


_FIND_EDUCATION_LEVEL_PERMISSIONS = {
    Permission.MANAGE_COURSES,
    Permission.AUTHOR_COURSE
}

_MANAGE_EDUCATION_LEVEL_PERMISSIONS = {
    Permission.MANAGE_COURSES,
    Permission.AUTHOR_COURSE
}


@router.get("/all", response_model=list[EducationLevelResponse])
async def find_all_education_levels(
        id: Annotated[Union[str, None], Cookie()] = None,
        db: AsyncSession = Depends(get_db),
        redis_db: Redis = Depends(get_redis_db),
    ):

    try:
        current_user = await get_session(id, redis_db)

        target_institution_id = current_user["institution"]["institutionId"]

        user_permissions = get_user_permissions(current_user)

        if not bool(user_permissions & _FIND_EDUCATION_LEVEL_PERMISSIONS):
            raise Unauthorized

        usecase = find_all_education_level_usecase.\
            FindAllEducationLevelUsecase(EducationLevelRepository(db))

        request_dto = find_all_education_level_request_dto.\
            FindAllEducationLevelRequestDTO(
                institution_id=target_institution_id
            )

        response_dto = await usecase.execute(request_dto)
        return [
            EducationLevelResponse.model_validate(education_level)
            for education_level in response_dto.all_education_levels
        ]

    except Unauthorized:
        raise HTTPException(status_code=401, detail=f"Unauthorized {user_permissions}")
    except NoRecordFound as error:
        raise HTTPException(status_code=404, detail=str(error))


@router.post("", response_model=EducationLevelResponse)
async def create_education_level(
        education_level: EducationLevelRequest,
        id: Annotated[Union[str, None], Cookie()] = None,
        db: AsyncSession = Depends(get_db),
        redis_db: Redis = Depends(get_redis_db),
    ):

    try:
        current_user = await get_session(id, redis_db)

        target_institution_id = current_user["institution"]["institutionId"]

        user_permissions = get_user_permissions(current_user)

        if not bool(user_permissions & _MANAGE_EDUCATION_LEVEL_PERMISSIONS):
            raise Unauthorized

        usecase = create_education_level_usecase.\
            CreateEducationLevelUsecase(EducationLevelRepository(db))

        request_dto = create_education_level_request_dto.\
            CreateEducationLevelRequestDTO(
                institution_id=target_institution_id,
                name=education_level.name,
            )

        response_dto = await usecase.execute(request_dto)
        return EducationLevelResponse.model_validate(response_dto)

    except Unauthorized:
        raise HTTPException(status_code=401, detail="Unauthorized")
    except NoRecordFound as error:
        raise HTTPException(status_code=404, detail=str(error))
    except AlreadyExists as error:
        raise HTTPException(status_code=409, detail=str(error))


@router.put("/{education_level_id}", response_model=EducationLevelResponse)
async def update_education_level(
        education_level_id: int,
        education_level: EducationLevelRequest,
        id: Annotated[Union[str, None], Cookie()] = None,
        db: AsyncSession = Depends(get_db),
        redis_db: Redis = Depends(get_redis_db),
    ):

    try:
        current_user = await get_session(id, redis_db)

        user_permissions = get_user_permissions(current_user)

        if not bool(user_permissions & _MANAGE_EDUCATION_LEVEL_PERMISSIONS):
            raise Unauthorized

        usecase = update_education_level_usecase.\
            UpdateEducationLevelUsecase(EducationLevelRepository(db))

        request_dto = update_education_level_request_dto.\
            UpdateEducationLevelRequestDTO(
                education_level_id=education_level_id,
                institution_id=int(current_user["institution"]["institutionId"]),
                name=education_level.name,
            )

        response_dto = await usecase.execute(request_dto)
        return EducationLevelResponse.model_validate(response_dto)

    except Unauthorized:
        raise HTTPException(status_code=401, detail="Unauthorized")
    except NoRecordFound as error:
        raise HTTPException(status_code=404, detail=str(error))


@router.delete("/{education_level_id}", response_model=EducationLevelDeletedResponse)
async def delete_education_level(
        education_level_id: int,
        id: Annotated[Union[str, None], Cookie()] = None,
        db: AsyncSession = Depends(get_db),
        redis_db: Redis = Depends(get_redis_db),
    ):

    try:
        current_user = await get_session(id, redis_db)

        user_permissions = get_user_permissions(current_user)

        if Permission.MANAGE_USERS not in user_permissions:
            raise Unauthorized

        usecase = delete_education_level_usecase.\
            DeleteEducationLevelUsecase(EducationLevelRepository(db))

        request_dto = delete_education_level_request_dto.\
            DeleteEducationLevelRequestDTO(
                education_level_id=education_level_id,
                institution_id=int(current_user["institution"]["institutionId"]),
            )

        response_dto = await usecase.execute(request_dto)
        return EducationLevelDeletedResponse.model_validate(response_dto)

    except Unauthorized:
        raise HTTPException(status_code=401, detail="Unauthorized")
    except NoRecordFound as error:
        raise HTTPException(status_code=404, detail=str(error))
    except IntegrityError:
        raise HTTPException(
            status_code=400,
            detail="Cannot delete an education level while it is assigned to at least one account!",
        )
