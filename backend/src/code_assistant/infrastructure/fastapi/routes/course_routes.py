from typing import Annotated, Union
from datetime import datetime
from fastapi import APIRouter, Cookie, Depends, HTTPException
from redis.asyncio import Redis
from src.code_assistant.infrastructure.cache_db.redis_db_singleton import get_redis_db
from sqlalchemy.ext.asyncio import AsyncSession

from src.code_assistant.domain.entities.permission import Permission
from src.code_assistant.infrastructure.db_config import get_db
from src.code_assistant.infrastructure.fastapi.routes.authentication_routes \
    import get_session, get_user_permissions

# DTOs
from src.code_assistant.application.dtos.requests.course_request_dtos import (
    find_one_course_request_dto, create_course_request_dto,
    update_course_request_dto, delete_course_request_dto,
    find_account_courses_request_dto, find_institution_courses_request_dto
)

# Usecases
from src.code_assistant.application.usecases.course_usecases import (
    find_one_course_usecase, create_course_usecase,
    update_course_usecase, delete_course_usecase, find_account_courses_usecase,
    find_institution_courses_usecase
)

# Repositories
from src.code_assistant.infrastructure.repositories.\
    sqlalchemy_postgresql_repository.course_repository import CourseRepository

# Pagination + Schemas
from src.code_assistant.adapters.utils.pagination import Pagination
from src.code_assistant.infrastructure.fastapi.schemas.course import (
    CourseResponse, CourseDeletedResponse, CourseListResponse, CoursePageResponse
)

# Body Parameter Models
from src.code_assistant.infrastructure.fastapi.body_parameter_models import (
    CreateCourseRequest, UpdateCourseRequest
)

# Exceptions
from src.code_assistant.domain.exceptions import (
    NoRecordFound, Unauthorized
)


router = APIRouter()


_FIND_COURSE_PERMISSIONS = {
    Permission.AUTHOR_COURSE,
    Permission.TAKE_COURSE,
    Permission.MANAGE_COURSES
}

_MODIFY_COURSE_PERMISSIONS = {
    Permission.MANAGE_COURSES
}

@router.get("/{course_id:int}", response_model=CourseResponse)
async def find_one_course(
        course_id: int,
        id: Annotated[Union[str, None], Cookie()] = None,
        db: AsyncSession = Depends(get_db),
        redis_db: Redis = Depends(get_redis_db),
    ):

    try:
        current_user = await get_session(id, redis_db)

        user_permissions = get_user_permissions(current_user)

        if not bool(user_permissions & _FIND_COURSE_PERMISSIONS):
            raise Unauthorized

        usecase = find_one_course_usecase.FindOneCourseUsecase(
            CourseRepository(db)
        )

        request_dto = find_one_course_request_dto.FindOneCourseRequestDTO(
            course_id=course_id,
            institution_id=int(current_user['institution']['institutionId']),
        )

        response_dto = await usecase.execute(request_dto)
        return CourseResponse.model_validate(response_dto)

    except Unauthorized:
        raise HTTPException(status_code=401, detail="Unauthorized")
    except NoRecordFound as error:
        raise HTTPException(status_code=404, detail=str(error))


@router.get("/account_courses", response_model=CourseListResponse)
async def find_account_courses(
        id: Annotated[Union[str, None], Cookie()] = None,
        db: AsyncSession = Depends(get_db),
        redis_db: Redis = Depends(get_redis_db),
    ):

    try:
        current_user = await get_session(id, redis_db)

        user_permissions = get_user_permissions(current_user)

        if not (user_permissions & _FIND_COURSE_PERMISSIONS):
            raise Unauthorized

        usecase = find_account_courses_usecase.FindAccountCoursesUsecase(
            CourseRepository(db)
        )

        request_dto = find_account_courses_request_dto.FindAccountCoursesRequestDTO(
            account_id=current_user['accountId'],
            institution_id=int(current_user['institution']['institutionId']),
        )

        response_dto = await usecase.execute(request_dto)
        return CourseListResponse(
            courses=[
                CourseResponse.model_validate(course)
                for course in response_dto.all_courses
            ]
        )

    except Unauthorized:
        raise HTTPException(status_code=401, detail="Unauthorized")
    except NoRecordFound as error:
        raise HTTPException(status_code=404, detail=str(error))


@router.get("/all/", response_model=CoursePageResponse)
async def find_institution_courses(
        page: int | None = None,
        coursesPerPage: int = 10,
        leftEdge: int = 2,
        leftCurrent: int = 2,
        rightEdge: int = 2,
        rightCurrent: int = 2,
        sortId: str | None = None,
        sortDir: str | None = None,
        title: str | None = None,
        instructor: str | None = None,
        id: Annotated[Union[str, None], Cookie()] = None,
        db: AsyncSession = Depends(get_db),
        redis_db: Redis = Depends(get_redis_db),
    ):

    try:
        current_user = await get_session(id, redis_db)

        user_permissions = get_user_permissions(current_user)

        if not bool(user_permissions & _MODIFY_COURSE_PERMISSIONS):
            raise Unauthorized

        usecase = find_institution_courses_usecase.FindInstitutionCoursesUsecase(
            CourseRepository(db)
        )

        target_institution_id = current_user['institution']['institutionId']

        request_dto = find_institution_courses_request_dto.\
            FindInstitutionCoursesRequestDTO(
                institution_id=target_institution_id,
                page=page,
                courses_per_page=coursesPerPage,
                left_edge=leftEdge,
                left_current=leftCurrent,
                right_edge=rightEdge,
                right_current=rightCurrent,
                sort_id=sortId,
                sort_direction=sortDir,
                title=title,
                instructor_name=instructor
            )

        response_dto = await usecase.execute(request_dto)
        pagination = Pagination()
        return CoursePageResponse(
            courses=[
                CourseResponse.model_validate(course)
                for course in response_dto.all_courses
            ],
            page_numbers=pagination.get_page_numbers(
                current_page=response_dto.page,
                total_records=response_dto.total_courses,
                left_edge=response_dto.left_edge,
                left_current=response_dto.left_current,
                right_edge=response_dto.right_edge,
                right_current=response_dto.right_current,
                records_per_page=response_dto.courses_per_page,
            ),
        )

    except Unauthorized:
        raise HTTPException(status_code=401, detail="Unauthorized")
    except NoRecordFound as error:
        raise HTTPException(status_code=404, detail=str(error))


@router.post("", response_model=CourseResponse)
async def create_course(
        course: CreateCourseRequest,
        id: Annotated[Union[str, None], Cookie()] = None,
        db: AsyncSession = Depends(get_db),
        redis_db: Redis = Depends(get_redis_db),
    ):

    try:
        current_user = await get_session(id, redis_db)

        user_permissions = get_user_permissions(current_user)

        if not bool(user_permissions & _MODIFY_COURSE_PERMISSIONS):
            raise Unauthorized

        usecase = create_course_usecase.CreateCourseUsecase(
            CourseRepository(db)
        )

        request_dto = create_course_request_dto.CreateCourseRequestDTO(
            institution_id=int(current_user['institution']['institutionId']),
            title=course.title,
            description=course.description,
            instructor_email=course.instructor_email,
            student_emails=course.student_emails
        )

        response_dto = await usecase.execute(request_dto)
        return CourseResponse.model_validate(response_dto)

    except Unauthorized:
        raise HTTPException(status_code=401, detail="Unauthorized")
    except NoRecordFound as error:
        raise HTTPException(status_code=404, detail=str(error))


@router.put("/{course_id}", response_model=CourseResponse)
async def update_course(
        course_id: int,
        course: UpdateCourseRequest,
        id: Annotated[Union[str, None], Cookie()] = None,
        db: AsyncSession = Depends(get_db),
        redis_db: Redis = Depends(get_redis_db),
    ):

    try:
        current_user = await get_session(id, redis_db)

        user_permissions = get_user_permissions(current_user)

        if not bool(user_permissions & _MODIFY_COURSE_PERMISSIONS):
            raise Unauthorized

        usecase = update_course_usecase.UpdateCourseUsecase(
            CourseRepository(db)
        )

        request_dto = update_course_request_dto.UpdateCourseRequestDTO(
            course_id=course_id,
            institution_id=int(current_user['institution']['institutionId']),
            title=course.title,
            description=course.description,
            created_at=datetime.fromisoformat(course.created_at),
            instructor_email=course.instructor_email,
            student_emails=course.student_emails
        )

        response_dto = await usecase.execute(request_dto)
        return CourseResponse.model_validate(response_dto)

    except Unauthorized:
        raise HTTPException(status_code=401, detail="Unauthorized")
    except NoRecordFound as error:
        raise HTTPException(status_code=404, detail=str(error))


@router.delete("/{course_id}", response_model=CourseDeletedResponse)
async def delete_course(
        course_id: int,
        id: Annotated[Union[str, None], Cookie()] = None,
        db: AsyncSession = Depends(get_db),
        redis_db: Redis = Depends(get_redis_db),
    ):

    try:
        current_user = await get_session(id, redis_db)

        user_permissions = get_user_permissions(current_user)

        if not bool(user_permissions & _MODIFY_COURSE_PERMISSIONS):
            raise Unauthorized

        usecase = delete_course_usecase.DeleteCourseUsecase(
            CourseRepository(db)
        )

        request_dto = delete_course_request_dto.DeleteCourseRequestDTO(
            course_id=course_id,
            institution_id=int(current_user['institution']['institutionId']),
        )

        response_dto = await usecase.execute(request_dto)
        return CourseDeletedResponse.model_validate(response_dto)

    except Unauthorized:
        raise HTTPException(status_code=401, detail="Unauthorized")
    except NoRecordFound as error:
        raise HTTPException(status_code=404, detail=str(error))
