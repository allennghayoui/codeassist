from typing import Annotated, Union
from fastapi import APIRouter, Cookie, Depends, HTTPException
from redis.asyncio import Redis
from src.code_assistant.infrastructure.cache_db.redis_db_singleton import get_redis_db
from sqlalchemy.ext.asyncio import AsyncSession

from src.code_assistant.domain.entities.permission import Permission
from src.code_assistant.infrastructure.db_config import get_db
from src.code_assistant.infrastructure.fastapi.routes.authentication_routes \
    import get_session, get_user_permissions

# Usecases
from src.code_assistant.application.usecases.exercise_feedback_usecases import (
    submit_exercise_feedback_usecase, get_exercise_feedback_summary_usecase
)

# DTOs
from src.code_assistant.application.dtos.requests.exercise_feedback_request_dtos import (
    submit_exercise_feedback_request_dto, get_exercise_feedback_summary_request_dto
)

# Repositories
from src.code_assistant.infrastructure.repositories.\
    sqlalchemy_postgresql_repository.exercise_feedback_repository import (
        ExerciseFeedbackRepository
    )

# Schemas
from src.code_assistant.infrastructure.fastapi.schemas.exercise_feedback import (
    ExerciseFeedbackSubmittedResponse, ExerciseFeedbackSummaryResponse
)

# Body parameters
from src.code_assistant.infrastructure.fastapi.body_parameter_models import (
    ExerciseFeedbackRequest
)

# Exceptions
from src.code_assistant.domain.exceptions import (
    NoRecordFound, Unauthorized
)

# Tenant isolation
from src.code_assistant.infrastructure.fastapi.tenant_ownership_gate import \
    TenantOwnershipGate


router = APIRouter()


@router.post("", response_model=ExerciseFeedbackSubmittedResponse)
async def submit_exercise_feedback(
        targetExerciseId: int,
        exercise_feedback: ExerciseFeedbackRequest,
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

        usecase = submit_exercise_feedback_usecase.\
            SubmitExerciseFeedbackUsecase(ExerciseFeedbackRepository(db))

        request_dto = submit_exercise_feedback_request_dto.\
            SubmitExerciseFeedbackRequestDTO(
                exercise_id=targetExerciseId,
                student_id=current_user["accountId"],
                exercise_feedback_comment=exercise_feedback.exercise_feedback_comment,
                programming_concept_feedbacks=[
                    submit_exercise_feedback_request_dto.ProgrammingConceptFeedbackInput(
                        programming_concept_id=concept_feedback.programming_concept_id,
                        difficulty=concept_feedback.difficulty,
                    )
                    for concept_feedback in exercise_feedback.programming_concept_feedbacks
                ],
            )

        response_dto = await usecase.execute(request_dto)
        return ExerciseFeedbackSubmittedResponse.model_validate(response_dto)

    except Unauthorized:
        raise HTTPException(status_code=401, detail="Unauthorized")
    except NoRecordFound as error:
        raise HTTPException(status_code=404, detail=str(error))


@router.get("/summary", response_model=ExerciseFeedbackSummaryResponse)
async def get_exercise_feedback_summary(
        targetExerciseId: int,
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

        usecase = get_exercise_feedback_summary_usecase.\
            GetExerciseFeedbackSummaryUsecase(ExerciseFeedbackRepository(db))

        request_dto = get_exercise_feedback_summary_request_dto.\
            GetExerciseFeedbackSummaryRequestDTO(
                exercise_id=targetExerciseId
            )

        response_dto = await usecase.execute(request_dto)
        return ExerciseFeedbackSummaryResponse.model_validate(response_dto)

    except Unauthorized:
        raise HTTPException(status_code=401, detail="Unauthorized")
    except NoRecordFound as error:
        raise HTTPException(status_code=404, detail=str(error))
