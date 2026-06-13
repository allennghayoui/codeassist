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
from src.code_assistant.application.usecases.difficulty_level_usecases import (
    find_all_difficulty_level_usecase
)

# DTOs
from src.code_assistant.application.dtos.requests.empty_request import EmptyRequest

# Repositories
from src.code_assistant.infrastructure.repositories.\
    sqlalchemy_postgresql_repository.difficulty_level_repository import (
        DifficultyLevelRepository
    )

# Schemas
from src.code_assistant.infrastructure.fastapi.schemas.difficulty_level import \
    DifficultyLevelResponse

# Exceptions
from src.code_assistant.domain.exceptions import (
    NoRecordFound, Unauthorized
)


router = APIRouter()


_FIND_DIFFICULTY_LEVEL_PERMISSIONS = {
    Permission.AUTHOR_COURSE
}


@router.get("/all/", response_model=list[DifficultyLevelResponse])
async def find_all_difficulty_levels(
        id: Annotated[Union[str, None], Cookie()] = None,
        db: AsyncSession = Depends(get_db),
        redis_db: Redis = Depends(get_redis_db),
    ):

    try:
        current_user = await get_session(id, redis_db)

        user_permissions = get_user_permissions(current_user)

        has_permission = bool(user_permissions & _FIND_DIFFICULTY_LEVEL_PERMISSIONS)

        if not has_permission:
            raise Unauthorized

        usecase = find_all_difficulty_level_usecase.\
            FindAllDifficultyLevelUsecase(DifficultyLevelRepository(db))

        response_dto = await usecase.execute(EmptyRequest())
        return [
            DifficultyLevelResponse.model_validate(difficulty_level)
            for difficulty_level in response_dto.all_difficulty_levels
        ]

    except Unauthorized:
        raise HTTPException(status_code=401, detail="Unauthorized")
    except NoRecordFound as error:
        raise HTTPException(status_code=404, detail=str(error))
