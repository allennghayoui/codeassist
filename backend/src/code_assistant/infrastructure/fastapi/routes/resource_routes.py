from typing import Annotated, Union
from fastapi import APIRouter, Cookie, Depends, HTTPException
from redis.asyncio import Redis
from src.code_assistant.infrastructure.cache_db.redis_db_singleton import get_redis_db

from src.code_assistant.domain.entities.permission import (
    Permission, PermissionCategories,
)
from src.code_assistant.infrastructure.fastapi.routes.authentication_routes \
    import get_session, get_user_permissions

from src.code_assistant.domain.exceptions import NoRecordFound, Unauthorized


router = APIRouter()


def _grouped_categories() -> list[dict]:
    return [
        {
            "name": category,
            "permissions": [{"name": p.value} for p in permissions],
        }
        for category, permissions in PermissionCategories.grouped()
    ]


@router.get("/all/")
async def find_all_resources(
        id: Annotated[Union[str, None], Cookie()] = None,
        redis_db: Redis = Depends(get_redis_db),
    ):
    try:
        current_user = await get_session(id, redis_db)

        user_permissions = get_user_permissions(current_user)

        if Permission.MANAGE_ROLES not in user_permissions:
            raise Unauthorized

        return _grouped_categories()
    except Unauthorized:
        raise HTTPException(status_code=401, detail="Unauthorized")
    except NoRecordFound as error:
        raise HTTPException(status_code=404, detail=str(error))
