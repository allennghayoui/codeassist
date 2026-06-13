from typing import Annotated, Union
from fastapi import APIRouter, Cookie, Depends, HTTPException
from redis.asyncio import Redis
from sqlalchemy.ext.asyncio import AsyncSession

from src.code_assistant.domain.entities.permission import Permission
from src.code_assistant.infrastructure.cache_db.redis_db_singleton import \
    get_redis_db
from src.code_assistant.infrastructure.db_config import get_db
from src.code_assistant.infrastructure.fastapi.routes.authentication_routes \
    import get_session, get_user_permissions

# DTOs
from src.code_assistant.application.dtos.requests.institution_request_dtos.\
    set_institution_ai_config_request_dto import \
        SetInstitutionAIConfigRequestDTO
from src.code_assistant.application.dtos.requests.institution_request_dtos.\
    get_institution_ai_config_request_dto import \
        GetInstitutionAIConfigRequestDTO

# Usecases
from src.code_assistant.application.usecases.institution_usecases.\
    set_institution_ai_config_usecase import SetInstitutionAIConfigUsecase
from src.code_assistant.application.usecases.institution_usecases.\
    get_institution_ai_config_usecase import GetInstitutionAIConfigUsecase

# Repositories
from src.code_assistant.infrastructure.repositories.\
    sqlalchemy_postgresql_repository.institution_ai_config_repository import \
        InstitutionAIConfigRepository

# Schemas
from src.code_assistant.infrastructure.fastapi.schemas.institution_ai_config \
    import InstitutionAIConfigResponse, InstitutionAIConfigStateResponse

# AI
from src.code_assistant.infrastructure.ai.config_cipher import ConfigCipher
from src.code_assistant.infrastructure.ai.ai_config_validator import \
    AIConfigValidator

# Body Parameters Model
from src.code_assistant.infrastructure.fastapi.body_parameter_models import \
    SetInstitutionAIConfigRequest

# Exceptions
from src.code_assistant.domain.exceptions import (
    Unauthorized, MissingInformation, InvalidAIConfig, UnsupportedAIProvider
)


router = APIRouter()


@router.get("", response_model=InstitutionAIConfigStateResponse)
async def get_institution_ai_config(
    id: Annotated[Union[str, None], Cookie()] = None,
    db: AsyncSession = Depends(get_db),
    redis_db: Redis = Depends(get_redis_db),
):

    try:
        current_user = await get_session(id, redis_db)

        user_permissions = get_user_permissions(current_user)
        if Permission.CONFIGURE_AI_TUTOR not in user_permissions:
            raise Unauthorized

        institution_id = current_user["institution"]["institutionId"]

        usecase = GetInstitutionAIConfigUsecase(
            config_repository=InstitutionAIConfigRepository(db),
        )

        request_dto = GetInstitutionAIConfigRequestDTO(
            institution_id=institution_id,
        )

        response_dto = await usecase.execute(request_dto)
        return InstitutionAIConfigStateResponse.model_validate(response_dto)

    except Unauthorized:
        raise HTTPException(status_code=401, detail="Unauthorized")


@router.put("", response_model=InstitutionAIConfigResponse)
async def set_institution_ai_config(
    ai_config: SetInstitutionAIConfigRequest,
    id: Annotated[Union[str, None], Cookie()] = None,
    db: AsyncSession = Depends(get_db),
    redis_db: Redis = Depends(get_redis_db),
):

    try:
        current_user = await get_session(id, redis_db)

        user_permissions = get_user_permissions(current_user)
        if Permission.CONFIGURE_AI_TUTOR not in user_permissions:
            raise Unauthorized

        institution_id = current_user["institution"]["institutionId"]

        usecase = SetInstitutionAIConfigUsecase(
            config_repository=InstitutionAIConfigRepository(db),
            cipher=ConfigCipher.from_env(),
            validator=AIConfigValidator(),
        )

        request_dto = SetInstitutionAIConfigRequestDTO(
            institution_id=institution_id,
            provider=ai_config.provider,
            model=ai_config.model,
            api_key=ai_config.api_key,
        )

        response_dto = await usecase.execute(request_dto)
        return InstitutionAIConfigResponse.model_validate(response_dto)

    except Unauthorized:
        raise HTTPException(status_code=401, detail="Unauthorized")
    except MissingInformation as error:
        raise HTTPException(status_code=400, detail=str(error))
    except UnsupportedAIProvider as error:
        raise HTTPException(status_code=400, detail=str(error))
    except InvalidAIConfig as error:
        raise HTTPException(status_code=400, detail=str(error))
