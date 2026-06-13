import os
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
from src.code_assistant.application.dtos.requests.exercise_solution_request_dtos \
    import (
        find_one_exercise_solution_request_dto,
        submit_exercise_solution_request_dto,
        run_exercise_solution_request_dto,
        grade_exercise_solution_request_dto,
        find_all_exercise_solution_request_dto,
    )

# Usecases
from src.code_assistant.application.usecases.exercise_solution_usecases import (
    find_one_exercise_solution_usecase, submit_exercise_solution_usecase,
    grade_exercise_solution_usecase, run_exercise_solution_usecase,
    find_all_exercise_solution_usecase,
)

# Repositories
from src.code_assistant.infrastructure.repositories.\
    sqlalchemy_postgresql_repository.exercise_solution_repository import \
        ExerciseSolutionRepository
from src.code_assistant.infrastructure.repositories.sqlalchemy_postgresql_repository.\
    account_repository import AccountRepository
from src.code_assistant.infrastructure.repositories.sqlalchemy_postgresql_repository.\
    exercise_repository import ExerciseRepository

# Pagination + Schemas
from src.code_assistant.adapters.utils.pagination import Pagination
from src.code_assistant.infrastructure.fastapi.schemas.exercise_solution import (
    ExerciseSolutionResponse, ExerciseSolutionSubmittedResponse,
    ExerciseSolutionRunResponse, ExerciseSolutionPageResponse,
)

# Code Runner
from src.code_assistant.infrastructure.judge0_code_runner import Judge0CodeRunner
from src.code_assistant.infrastructure.sandbox_code_runner import SandboxCodeRunner

# Body Parameters Model
from src.code_assistant.infrastructure.fastapi.body_parameter_models import (
    ExerciseSolutionRequest, SubmitExerciseSolutionRequest, RunExerciseSolutionRequest,
)

# Exceptions
from src.code_assistant.domain.exceptions import (
    NoRecordFound, Unauthorized
)

# Tenant isolation
from src.code_assistant.infrastructure.fastapi.tenant_ownership_gate import \
    TenantOwnershipGate


router = APIRouter()


_STUDENT_READ_SOLUTION_PERMISSION = {
    Permission.SUBMIT_EXERCISE,
}


@router.get("/", response_model=ExerciseSolutionResponse)
async def find_one_exercise_solution_by_student_and_exercise(
        targetExerciseId: int | None = None,
        id: Annotated[Union[str, None], Cookie()] = None,
        db: AsyncSession = Depends(get_db),
        redis_db: Redis = Depends(get_redis_db),
    ):

    try:
        current_user = await get_session(id, redis_db)

        user_permissions = get_user_permissions(current_user)

        if not bool(user_permissions & _STUDENT_READ_SOLUTION_PERMISSION):
            raise Unauthorized

        usecase = find_one_exercise_solution_usecase.\
            FindOneExerciseSolutionUsecase(ExerciseSolutionRepository(db))

        if targetExerciseId is not None:
            await TenantOwnershipGate.assert_exercise_owned(
                db, targetExerciseId, current_user["institution"]["institutionId"]
            )

        request_dto = find_one_exercise_solution_request_dto.\
            FindOneExerciseSolutionRequestDTO(
                exercise_id=targetExerciseId,
                student_id=current_user["accountId"],
            )

        response_dto = await usecase.execute(request_dto)
        return ExerciseSolutionResponse.model_validate(response_dto)

    except Unauthorized:
        raise HTTPException(status_code=401, detail="Unauthorized")
    except NoRecordFound as error:
        raise HTTPException(status_code=404, detail=str(error))


@router.get("/{exercise_solution_id}", response_model=ExerciseSolutionResponse)
async def find_one_exercise_solution_by_id(
        exercise_solution_id: int,
        id: Annotated[Union[str, None], Cookie()] = None,
        db: AsyncSession = Depends(get_db),
        redis_db: Redis = Depends(get_redis_db),
    ):

    try:
        current_user = await get_session(id, redis_db)

        user_permissions = get_user_permissions(current_user)

        if Permission.GRADE_SUBMISSIONS not in user_permissions:
            raise Unauthorized

        usecase = find_one_exercise_solution_usecase.\
            FindOneExerciseSolutionUsecase(ExerciseSolutionRepository(db))

        await TenantOwnershipGate.assert_exercise_solution_owned(
            db, exercise_solution_id, current_user["institution"]["institutionId"]
        )

        request_dto = find_one_exercise_solution_request_dto.\
            FindOneExerciseSolutionRequestDTO(
                exercise_solution_id=exercise_solution_id,
            )

        response_dto = await usecase.execute(request_dto)
        return ExerciseSolutionResponse.model_validate(response_dto)

    except Unauthorized:
        raise HTTPException(status_code=401, detail="Unauthorized")
    except NoRecordFound as error:
        raise HTTPException(status_code=404, detail=str(error))


@router.get("/all/", response_model=ExerciseSolutionPageResponse)
async def find_all_exercise_solution(
        targetExerciseId: int,
        page: int,
        exerciseSolutionsPerPage: int = 10,
        leftEdge: int = 2,
        leftCurrent: int = 2,
        rightEdge: int = 2,
        rightCurrent: int = 2,
        sortId: str | None = None,
        sortDir: str | None = None,
        filters: str | None = None,
        id: Annotated[Union[str, None], Cookie()] = None,
        db: AsyncSession = Depends(get_db),
        redis_db: Redis = Depends(get_redis_db),
    ):

    try:
        current_user = await get_session(id, redis_db)

        user_permissions = get_user_permissions(current_user)

        if Permission.GRADE_SUBMISSIONS not in user_permissions:
            raise Unauthorized

        await TenantOwnershipGate.assert_exercise_owned(
            db, targetExerciseId, current_user["institution"]["institutionId"]
        )

        usecase = find_all_exercise_solution_usecase.\
            FindAllExerciseSolutionUsecase(ExerciseSolutionRepository(db))

        request_dto = find_all_exercise_solution_request_dto.\
            FindAllExerciseSolutionRequestDTO(
                exercise_id=targetExerciseId,
                page=page,
                exercise_solutions_per_page=exerciseSolutionsPerPage,
                left_edge=leftEdge,
                left_current=leftCurrent,
                right_edge=rightEdge,
                right_current=rightCurrent,
                sort_id=sortId,
                sort_direction=sortDir,
                filters=filters,
            )

        response_dto = await usecase.execute(request_dto)
        pagination = Pagination()
        return ExerciseSolutionPageResponse(
            exercise_solutions=[
                ExerciseSolutionResponse.model_validate(exercise_solution)
                for exercise_solution in response_dto.paginated_exercise_solutions
            ],
            page_numbers=pagination.get_page_numbers(
                current_page=response_dto.page,
                total_records=response_dto.total_exercise_solutions,
                left_edge=response_dto.left_edge,
                left_current=response_dto.left_current,
                right_edge=response_dto.right_edge,
                right_current=response_dto.right_current,
                records_per_page=response_dto.exercise_solutions_per_page,
            ),
        )

    except Unauthorized:
        raise HTTPException(status_code=401, detail="Unauthorized")
    except NoRecordFound as error:
        raise HTTPException(status_code=404, detail=str(error))


@router.post("", response_model=ExerciseSolutionSubmittedResponse)
async def submit_exercise_solution(
        targetExerciseId: int,
        exercise_solution: SubmitExerciseSolutionRequest,
        id: Annotated[Union[str, None], Cookie()] = None,
        db: AsyncSession = Depends(get_db),
        redis_db: Redis = Depends(get_redis_db),
    ):

    try:
        current_user = await get_session(id, redis_db)

        user_permissions = get_user_permissions(current_user)

        if Permission.SUBMIT_EXERCISE not in user_permissions:
            raise Unauthorized

        await TenantOwnershipGate.assert_exercise_owned(
            db, targetExerciseId, current_user["institution"]["institutionId"]
        )

        usecase = submit_exercise_solution_usecase.SubmitExerciseSolutionUsecase(
            exercise_solution_repository=ExerciseSolutionRepository(db),
            account_repository=AccountRepository(db),
            exercise_repository=ExerciseRepository(db),
        )

        request_dto = submit_exercise_solution_request_dto.\
            SubmitExerciseSolutionRequestDTO(
                student_id=current_user["accountId"],
                exercise_id=targetExerciseId,
                exercise_solution_content=
                    exercise_solution.exercise_solution_content,
            )

        response_dto = await usecase.execute(request_dto)
        return ExerciseSolutionSubmittedResponse.model_validate(response_dto)

    except Unauthorized:
        raise HTTPException(status_code=401, detail="Unauthorized")
    except NoRecordFound as error:
        raise HTTPException(status_code=404, detail=str(error))


@router.post("/run/{exercise_id}", response_model=ExerciseSolutionRunResponse)
async def run_exercise_solution(
        exercise_id: int,
        run_exercise_solution_body: RunExerciseSolutionRequest,
        id: Annotated[Union[str, None], Cookie()] = None,
        db: AsyncSession = Depends(get_db),
        redis_db: Redis = Depends(get_redis_db),
    ):

    try:
        current_user = await get_session(id, redis_db)

        user_permissions = get_user_permissions(current_user)

        has_permission = bool(user_permissions & {
            Permission.SUBMIT_EXERCISE,
            Permission.GRADE_SUBMISSIONS,
        })

        if not has_permission:
            raise Unauthorized

        await TenantOwnershipGate.assert_exercise_owned(
            db, exercise_id, current_user["institution"]["institutionId"]
        )

        usecase = run_exercise_solution_usecase.RunExerciseSolutionUsecase(
            code_runner=_resolve_code_runner(),
            exercise_repository=ExerciseRepository(db)
        )

        request_dto = run_exercise_solution_request_dto.\
            RunExerciseSolutionRequestDTO(
                exercise_id=exercise_id,
                exercise_solution_content=
                    run_exercise_solution_body.exercise_solution_content,
            )

        response_dto = await usecase.execute(request_dto)
        return ExerciseSolutionRunResponse.model_validate(response_dto)

    except Unauthorized:
        raise HTTPException(status_code=401, detail="Unauthorized")
    except NoRecordFound as error:
        raise HTTPException(status_code=404, detail=str(error))


@router.put("/{exercise_solution_id}", response_model=ExerciseSolutionResponse)
async def grade_exercise_solution(
        exercise_solution_id: int,
        targetExerciseId: int,
        exercise_solution: ExerciseSolutionRequest,
        id: Annotated[Union[str, None], Cookie()] = None,
        db: AsyncSession = Depends(get_db),
        redis_db: Redis = Depends(get_redis_db),
    ):

    try:
        current_user = await get_session(id, redis_db)

        user_permissions = get_user_permissions(current_user)

        if Permission.GRADE_SUBMISSIONS not in user_permissions:
            raise Unauthorized

        await TenantOwnershipGate.assert_exercise_owned(
            db, targetExerciseId, current_user["institution"]["institutionId"]
        )

        usecase = grade_exercise_solution_usecase.\
            GradeExerciseSolutionUsecase(
                exercise_solution_repository=ExerciseSolutionRepository(db),
                exercise_repository=ExerciseRepository(db),
            )

        if exercise_solution.current_grade is None:
            raise HTTPException(
                status_code=400,
                detail="A grade is required to grade a solution"
            )

        request_dto = grade_exercise_solution_request_dto.\
            GradeExerciseSolutionRequestDTO(
                exercise_solution_id=exercise_solution_id,
                exercise_id=targetExerciseId,
                current_grade=exercise_solution.current_grade,
                instructor_comments=exercise_solution.instructor_comments or "",
            )

        response_dto = await usecase.execute(request_dto)
        return ExerciseSolutionResponse.model_validate(response_dto)

    except Unauthorized:
        raise HTTPException(status_code=401, detail="Unauthorized")
    except NoRecordFound as error:
        raise HTTPException(status_code=404, detail=str(error))


def _make_code_runner(name: str):
    if name == "sandbox":
        return SandboxCodeRunner()
    return Judge0CodeRunner()


def _resolve_code_runner():
    primary_name = os.getenv("CODE_RUNNER", "judge0").strip().lower()
    primary = _make_code_runner(primary_name)

    return primary
