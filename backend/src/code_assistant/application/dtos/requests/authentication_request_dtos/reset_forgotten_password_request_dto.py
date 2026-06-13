from dataclasses import dataclass


@dataclass
class ResetForgottenPasswordRequestDTO:

    def __init__(self, new_password: str, forgot_password_request_id: str):
        
        self._forgot_password_request_id = forgot_password_request_id
        self._new_password = new_password
    
    
    @property
    def forgot_password_request_id(self) -> str:
        return self._forgot_password_request_id
    
    
    @property
    def new_password(self) -> str:
        return self._new_password