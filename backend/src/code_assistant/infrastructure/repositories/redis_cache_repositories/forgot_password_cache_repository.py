from datetime import datetime, timedelta
import json
from redis.asyncio import Redis

# Entities
from src.code_assistant.domain.entities.forgot_password_request import ForgotPasswordRequest

# Interfaces
from src.code_assistant.application.interfaces.cache_repositories_interfaces.\
    forgot_password_cache_repository_interface import IForgotPasswordCacheRepository

# DB To Entity Converter
from src.code_assistant.infrastructure.utils.db_to_entity_converters.\
    forgot_password_request_db_to_entity_converter import ForgotPasswordRequestDBToEntityConverter

# Exceptions
from src.code_assistant.domain.exceptions import Unauthorized


class ForgotPasswordCacheRepository(IForgotPasswordCacheRepository):
    
    def __init__(self, db: Redis):
        self._db = db
    
    
    async def insert_forgot_password_request(self,
            forgot_password_request: ForgotPasswordRequest
        ):
        
        try:
            await self._db.set(
                f'forgot_password_request:{forgot_password_request.request_id}',
                value=json.dumps({
                    "request_id": forgot_password_request.request_id,
                    "requested_at": forgot_password_request.requested_at.isoformat(),
                    "account_id": forgot_password_request.account_id
                }),
                ex=timedelta(hours=12)
            )
        except Exception as error:
            raise error
    
    
    async def find_forgot_password_request(self, request_id: str):
        
        try:
            forgot_password_request = json.loads(await self._db.get(
                f'forgot_password_request:{request_id}'
            ))
            
            if forgot_password_request is None:
                raise Unauthorized
            
            forgot_password_request_dict = {
                "request_id": forgot_password_request["request_id"],
                "requested_at": datetime.fromisoformat(
                    forgot_password_request["requested_at"]
                ),
                "account_id": forgot_password_request["account_id"]
            }
            
            return ForgotPasswordRequest(**forgot_password_request_dict)
        except Exception as error:
            raise error
    
    
    async def delete_forgot_password_request(self, request_id: str) -> None:
        
        try:
            await self._db.delete(f'forgot_password_request:{request_id}')
            
        except Exception as error:
            raise error