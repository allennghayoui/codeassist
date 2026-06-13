from dataclasses import dataclass


@dataclass
class ResetPasswordRequestDTO:
    
    def __init__(self, account_id: int, old_password: str, new_password: str):
        self._account_id = account_id
        self._old_password = old_password
        self._new_password = new_password
    
    
    @property
    def account_id(self) -> int:
        return self._account_id
    
    
    @property
    def old_password(self) -> str:
        return self._old_password
    
    
    @property
    def new_password(self) -> str:
        return self._new_password