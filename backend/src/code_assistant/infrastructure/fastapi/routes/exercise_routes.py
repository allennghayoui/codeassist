from datetime import datetime
from typing import Annotated, Union
from fastapi import APIRouter, Cookie, Depends, HTTPException
from redis.asyncio import Redis
from src.code_assistant.infrastructure.cache_db.redis_db_singleton import get_redis_db
from sqlalchemy.ext.asyncio import AsyncSession

from src.code_assistant.domain.entities.permission import Permission
from src.code_assistant.infrastructure.db_config import get_db
from src.code_assistant.domain.entities.starter_code import StarterCode
from src.code_assistant.infrastructure.fastapi.routes.authentication_routes \
    import get_session, get_user_permissions

# DTOs
from src.code_assistant.application.dtos.requests.exercise_request_dtos import (
    find_one_exercise_request_dto, update_exercise_request_dto,
    delete_exercise_request_dto, create_exercise_request_dto,
    find_all_exercise_request_dto
)

# Usecases
from src.code_assistant.application.usecases.exercise_usecases import (
    find_one_exercise_usecase, find_all_exercise_usecase,
    create_exercise_usecase, update_exercise_usecase,
    delete_exercise_usecase
)

# Repositories
from src.code_assistant.infrastructure.repositories.\
    sqlalchemy_postgresql_repository.exercise_repository import ExerciseRepository

# Schemas
from src.code_assistant.infrastructure.fastapi.schemas.exercise import (
    ExerciseResponse, ExerciseDeletedResponse
)

# Body Parameters Models
from src.code_assistant.infrastructure.fastapi.body_parameter_models import (
    ExerciseRequest
)

# Exceptions
from src.code_assistant.domain.exceptions import (
    NoRecordFound, Unauthorized, UnsupportedProgrammingLanguage
)

# Tenant isolation
from src.code_assistant.infrastructure.fastapi.tenant_ownership_gate import \
    TenantOwnershipGate


router = APIRouter()


_READ_EXERCISE_PERMISSIONS = {
    Permission.AUTHOR_COURSE,
    Permission.TAKE_COURSE
}

_MODIFY_EXERCISE_PERMISSIONS = {
    Permission.AUTHOR_COURSE
}


@router.get("/{exercise_id}", response_model=ExerciseResponse)
async def find_one_exercise(
        exercise_id: int,
        id: Annotated[Union[str, None], Cookie()] = None,
        db: AsyncSession = Depends(get_db),
        redis_db: Redis = Depends(get_redis_db),
    ):

    try:
        current_user = await get_session(id, redis_db)

        user_permissions = get_user_permissions(current_user)

        if not bool(user_permissions & _READ_EXERCISE_PERMISSIONS):
            raise Unauthorized

        await TenantOwnershipGate.assert_exercise_owned(
            db, exercise_id, current_user["institution"]["institutionId"]
        )

        usecase = find_one_exercise_usecase.FindOneExerciseUsecase(
            ExerciseRepository(db)
        )

        request_dto = find_one_exercise_request_dto.FindOneExerciseRequestDTO(
            exercise_id=exercise_id
        )

        response_dto = await usecase.execute(request_dto)
        return ExerciseResponse.model_validate(response_dto)

    except Unauthorized:
        raise HTTPException(status_code=401, detail="Unauthorized")
    except NoRecordFound as error:
        raise HTTPException(status_code=404, detail=str(error))


@router.get("/all/", response_model=list[ExerciseResponse])
async def find_all_course_exercises(
        targetCourseId: int,
        id: Annotated[Union[str, None], Cookie()] = None,
        db: AsyncSession = Depends(get_db),
        redis_db: Redis = Depends(get_redis_db),
    ):

    try:
        current_user = await get_session(id, redis_db)

        user_permissions = get_user_permissions(current_user)

        if not bool(user_permissions & _READ_EXERCISE_PERMISSIONS):
            raise Unauthorized

        await TenantOwnershipGate.assert_course_owned(
            db, targetCourseId, current_user["institution"]["institutionId"]
        )

        usecase = find_all_exercise_usecase.FindAllExerciseUsecase(
            ExerciseRepository(db)
        )

        request_dto = find_all_exercise_request_dto.FindAllExerciseRequestDTO(
            target_course_id=targetCourseId
        )

        response_dto = await usecase.execute(request_dto)
        return [
            ExerciseResponse.model_validate(exercise)
            for exercise in response_dto.all_exercises
        ]

    except Unauthorized:
        raise HTTPException(status_code=401, detail="Unauthorized")
    except NoRecordFound as error:
        raise HTTPException(status_code=404, detail=str(error))


@router.post("/", response_model=ExerciseResponse)
async def create_exercise(
        targetCourseId: int,
        exercise: ExerciseRequest,
        id: Annotated[Union[str, None], Cookie()] = None,
        db: AsyncSession = Depends(get_db),
        redis_db: Redis = Depends(get_redis_db),
    ):

    try:
        current_user = await get_session(id, redis_db)

        user_permissions = get_user_permissions(current_user)

        if not bool(user_permissions & _MODIFY_EXERCISE_PERMISSIONS):
            raise Unauthorized

        await TenantOwnershipGate.assert_course_owned(
            db, targetCourseId, current_user["institution"]["institutionId"]
        )

        usecase = create_exercise_usecase.CreateExerciseUsecase(
            ExerciseRepository(db)
        )

        request_dto = create_exercise_request_dto.CreateExerciseRequestDTO(
            institution_id=current_user["institution"]["institutionId"],
            course_id=targetCourseId,
            title=exercise.title,
            programming_language=exercise.programming_language,
            exercise_given=exercise.exercise_given,
            unit_tests=exercise.unit_tests,
            proposed_solution=exercise.proposed_solution,
            deadline=datetime.fromisoformat(exercise.deadline) if exercise.deadline else None,
            difficulty_level_id=exercise.difficulty_level_id,
            programming_concepts=exercise.programming_concepts,
            simulator_id=exercise.simulator_id,
            starter_code=StarterCode(code=exercise.starter_code.code, editable_lines=exercise.starter_code.editable_lines) if exercise.starter_code else None,
            max_grade=exercise.max_grade,
            exercise_prerequisites_ids=exercise.exercise_prerequisites_ids,
            lecture_prerequisites_ids=exercise.lecture_prerequisites_ids
        )

        response_dto = await usecase.execute(request_dto)
        return ExerciseResponse.model_validate(response_dto)

    except Unauthorized:
        raise HTTPException(status_code=401, detail="Unauthorized")
    except UnsupportedProgrammingLanguage as error:
        raise HTTPException(status_code=400, detail=str(error))
    except NoRecordFound as error:
        raise HTTPException(status_code=404, detail=str(error))

@router.put("/{exercise_id}", response_model=ExerciseResponse)
async def update_exercise(
        exercise_id: int,
        targetCourseId: int,
        exercise: ExerciseRequest,
        id: Annotated[Union[str, None], Cookie()] = None,
        db: AsyncSession = Depends(get_db),
        redis_db: Redis = Depends(get_redis_db),
    ):

    try:
        current_user = await get_session(id, redis_db)

        user_permissions = get_user_permissions(current_user)

        if not bool(user_permissions & _MODIFY_EXERCISE_PERMISSIONS):
            raise Unauthorized

        await TenantOwnershipGate.assert_exercise_owned(
            db, exercise_id, current_user["institution"]["institutionId"]
        )
        await TenantOwnershipGate.assert_course_owned(
            db, targetCourseId, current_user["institution"]["institutionId"]
        )

        usecase = update_exercise_usecase.UpdateExerciseUsecase(
            ExerciseRepository(db)
        )

        request_dto = update_exercise_request_dto.UpdateExerciseRequestDTO(
            institution_id=current_user["institution"]["institutionId"],
            exercise_id=exercise_id,
            course_id=targetCourseId,
            title=exercise.title,
            programming_language=exercise.programming_language,
            exercise_given=exercise.exercise_given,
            unit_tests=exercise.unit_tests,
            proposed_solution=exercise.proposed_solution,
            created_at=exercise.created_at,
            deadline=datetime.fromisoformat(exercise.deadline) if exercise.deadline else None,
            difficulty_level_id=exercise.difficulty_level_id,
            programming_concepts=exercise.programming_concepts,
            simulator_id=exercise.simulator_id,
            starter_code=StarterCode(code=exercise.starter_code.code, editable_lines=exercise.starter_code.editable_lines) if exercise.starter_code else None,
            max_grade=exercise.max_grade,
            exercise_prerequisites_ids=exercise.exercise_prerequisites_ids,
            lecture_prerequisites_ids=exercise.lecture_prerequisites_ids
        )

        response_dto = await usecase.execute(request_dto)
        return ExerciseResponse.model_validate(response_dto)

    except Unauthorized:
        raise HTTPException(status_code=401, detail="Unauthorized")
    except NoRecordFound as error:
        raise HTTPException(status_code=404, detail=str(error))


@router.delete("/{exercise_id}", response_model=ExerciseDeletedResponse)
async def delete_exercise(
        exercise_id: int,
        id: Annotated[Union[str, None], Cookie()] = None,
        db: AsyncSession = Depends(get_db),
        redis_db: Redis = Depends(get_redis_db),
    ):

    try:
        current_user = await get_session(id, redis_db)

        user_permissions = get_user_permissions(current_user)

        if not bool(user_permissions & _MODIFY_EXERCISE_PERMISSIONS):
            raise Unauthorized

        await TenantOwnershipGate.assert_exercise_owned(
            db, exercise_id, current_user["institution"]["institutionId"]
        )

        usecase = delete_exercise_usecase.DeleteExerciseUsecase(
            ExerciseRepository(db)
        )

        request_dto = delete_exercise_request_dto.DeleteExerciseRequestDTO(
            exercise_id=exercise_id
        )

        response_dto = await usecase.execute(request_dto)
        return ExerciseDeletedResponse.model_validate(response_dto)

    except Unauthorized:
        raise HTTPException(status_code=401, detail="Unauthorized")
    except NoRecordFound as error:
        raise HTTPException(status_code=404, detail=str(error))
