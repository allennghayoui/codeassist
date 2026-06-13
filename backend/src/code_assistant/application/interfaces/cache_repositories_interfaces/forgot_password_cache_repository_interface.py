from abc import ABC, abstractmethod

# Entities
from src.code_assistant.domain.entities.forgot_password_request import ForgotPasswordRequest


class IForgotPasswordCacheRepository(ABC):
    
    @abstractmethod
    async def insert_forgot_password_request(self,
            forgot_password_request: ForgotPasswordRequest
        ) -> None:
        ...
    
    
    @abstractmethod
    async def find_forgot_password_request(self, request_id: str
        ) -> ForgotPasswordRequest:
        ...
    
    
    @abstractmethod
    async def delete_forgot_password_request(self, request_id: str):
        ...