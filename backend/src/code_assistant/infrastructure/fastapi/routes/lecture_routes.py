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
from src.code_assistant.application.dtos.requests.lecture_request_dtos import (
    find_one_lecture_request_dto, create_lecture_request_dto,
    update_lecture_request_dto, delete_lecture_request_dto,
    find_all_lecture_request_dto
)

# Usecases
from src.code_assistant.application.usecases.lecture_usecases import (
    find_one_lecture_usecase, find_all_lecture_usecase,
    create_lecture_usecase, update_lecture_usecase,
    delete_lecture_usecase
)

# Repositories
from src.code_assistant.infrastructure.repositories.\
    sqlalchemy_postgresql_repository.lecture_repository import \
        LectureRepository

# Schemas
from src.code_assistant.infrastructure.fastapi.schemas.lecture import (
    LectureResponse, LectureDeletedResponse
)

# Body Parameters Model
from src.code_assistant.infrastructure.fastapi.body_parameter_models import \
    LectureRequest

# Exceptions
from src.code_assistant.domain.exceptions import (
    NoRecordFound, Unauthorized
)

# Tenant isolation
from src.code_assistant.infrastructure.fastapi.tenant_ownership_gate import \
    TenantOwnershipGate


router = APIRouter()


_READ_LECTURE_PERMISSIONS = {
    Permission.AUTHOR_COURSE,
    Permission.TAKE_COURSE
}

_MODIFY_LECTURE_PERMISSIONS = {
    Permission.AUTHOR_COURSE,
}


@router.get("/{lectureId}", response_model=LectureResponse)
async def find_one_lecture(
        lectureId: int,
        id: Annotated[Union[str, None], Cookie()] = None,
        db: AsyncSession = Depends(get_db),
        redis_db: Redis = Depends(get_redis_db),
    ):

    try:
        current_user = await get_session(id, redis_db)

        user_permissions = get_user_permissions(current_user)

        if not bool(user_permissions & _READ_LECTURE_PERMISSIONS):
            raise Unauthorized

        await TenantOwnershipGate.assert_lecture_owned(
            db, lectureId, current_user["institution"]["institutionId"]
        )

        usecase = find_one_lecture_usecase.FindOneLectureUsecase(
            LectureRepository(db)
        )

        request_dto = find_one_lecture_request_dto.FindOneLectureRequestDTO(
            lecture_id=lectureId
        )

        response_dto = await usecase.execute(request_dto)
        return LectureResponse.model_validate(response_dto)

    except Unauthorized:
        raise HTTPException(status_code=401, detail="Unauthorized")
    except NoRecordFound as error:
        raise HTTPException(status_code=404, detail=str(error))


@router.get("/all/", response_model=list[LectureResponse])
async def find_all_course_lectures(
        targetCourseId: int,
        id: Annotated[Union[str, None], Cookie()] = None,
        db: AsyncSession = Depends(get_db),
        redis_db: Redis = Depends(get_redis_db),
    ):

    try:
        current_user = await get_session(id, redis_db)

        user_permissions = get_user_permissions(current_user)

        if not bool(user_permissions & _READ_LECTURE_PERMISSIONS):
            raise Unauthorized

        await TenantOwnershipGate.assert_course_owned(
            db, targetCourseId, current_user["institution"]["institutionId"]
        )

        usecase = find_all_lecture_usecase.FindAllLectureUsecase(
            LectureRepository(db)
        )

        request_dto = find_all_lecture_request_dto.FindAllLectureRequestDTO(
            target_course_id=targetCourseId
        )

        response_dto = await usecase.execute(request_dto)
        return [
            LectureResponse.model_validate(lecture)
            for lecture in response_dto.all_lectures
        ]

    except Unauthorized:
        raise HTTPException(status_code=401, detail="Unauthorized")
    except NoRecordFound as error:
        raise HTTPException(status_code=404, detail=str(error))


@router.post("", response_model=LectureResponse)
async def create_lecture(
        targetCourseId: int,
        lecture: LectureRequest,
        id: Annotated[Union[str, None], Cookie()] = None,
        db: AsyncSession = Depends(get_db),
        redis_db: Redis = Depends(get_redis_db),
    ):

    try:
        current_user = await get_session(id, redis_db)

        user_permissions = get_user_permissions(current_user)

        if not bool(user_permissions & _MODIFY_LECTURE_PERMISSIONS):
            raise Unauthorized

        await TenantOwnershipGate.assert_course_owned(
            db, targetCourseId, current_user["institution"]["institutionId"]
        )

        usecase = create_lecture_usecase.CreateLectureUsecase(
            LectureRepository(db)
        )

        request_dto = create_lecture_request_dto.CreateLectureRequestDTO(
            name=lecture.name,
            lecture_slides_uri=str(lecture.lecture_slides_uri),
            course_id=targetCourseId
        )

        response_dto = await usecase.execute(request_dto)
        return LectureResponse.model_validate(response_dto)

    except Unauthorized:
        raise HTTPException(status_code=401, detail="Unauthorized")
    except NoRecordFound as error:
        raise HTTPException(status_code=404, detail=str(error))


@router.put("/{lectureId}", response_model=LectureResponse)
async def update_lecture(
        lectureId: int,
        lecture: LectureRequest,
        id: Annotated[Union[str, None], Cookie()] = None,
        db: AsyncSession = Depends(get_db),
        redis_db: Redis = Depends(get_redis_db),
    ):

    try:
        current_user = await get_session(id, redis_db)

        user_permissions = get_user_permissions(current_user)

        if not bool(user_permissions & _MODIFY_LECTURE_PERMISSIONS):
            raise Unauthorized

        await TenantOwnershipGate.assert_lecture_owned(
            db, lectureId, current_user["institution"]["institutionId"]
        )

        usecase = update_lecture_usecase.UpdateLectureUsecase(
            LectureRepository(db)
        )

        request_dto = update_lecture_request_dto.UpdateLectureRequestDTO(
            lecture_id=lectureId,
            name=lecture.name,
            lecture_slides_uri=str(lecture.lecture_slides_uri)
        )

        response_dto = await usecase.execute(request_dto)
        return LectureResponse.model_validate(response_dto)

    except Unauthorized:
        raise HTTPException(status_code=401, detail="Unauthorized")
    except NoRecordFound as error:
        raise HTTPException(status_code=404, detail=str(error))


@router.delete("/{lecture_id}", response_model=LectureDeletedResponse)
async def delete_lecture(
        lecture_id: int,
        id: Annotated[Union[str, None], Cookie()] = None,
        db: AsyncSession = Depends(get_db),
        redis_db: Redis = Depends(get_redis_db),
    ):

    try:
        current_user = await get_session(id, redis_db)

        user_permissions = get_user_permissions(current_user)

        if not bool(user_permissions & _MODIFY_LECTURE_PERMISSIONS):
            raise Unauthorized

        await TenantOwnershipGate.assert_lecture_owned(
            db, lecture_id, current_user["institution"]["institutionId"]
        )

        usecase = delete_lecture_usecase.DeleteLectureUsecase(
            LectureRepository(db)
        )

        request_dto = delete_lecture_request_dto.DeleteLectureRequestDTO(
            lecture_id=lecture_id
        )

        response_dto = await usecase.execute(request_dto)
        return LectureDeletedResponse.model_validate(response_dto)

    except Unauthorized:
        raise HTTPException(status_code=401, detail="Unauthorized")
    except NoRecordFound as error:
        raise HTTPException(status_code=404, detail=str(error))
