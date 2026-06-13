class LoginRequestDTO:

    def __init__(self, email: str, password: str | None = None):
        
        self._email = email
        self._password = password
    
    
    @property
    def email(self) -> str:
        return self._email
    
    
    @property
    def password(self) -> str | None:
        return self._password