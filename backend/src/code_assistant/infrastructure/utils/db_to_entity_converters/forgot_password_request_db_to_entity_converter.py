
# Entities
from datetime import datetime
from src.code_assistant.domain.entities.forgot_password_request import ForgotPasswordRequest

# Interfaces
from src.code_assistant.infrastructure.utils.db_to_entity_converter_interface \
    import IDBToEntityConverter

# DB Models
from src.code_assistant.infrastructure.db_config import ForgotPasswordRequestDBModel

class ForgotPasswordRequestDBToEntityConverter(
        IDBToEntityConverter[ForgotPasswordRequestDBModel, ForgotPasswordRequest]
    ):
    
    @staticmethod
    async def db_to_entity(db_model: ForgotPasswordRequestDBModel) -> ForgotPasswordRequest:
        
        return ForgotPasswordRequest(
            request_id=db_model.request_id,
            requested_at=datetime.fromisoformat(db_model.requested_at),
            account_id=db_model.account_id
        )