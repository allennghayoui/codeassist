class FindOneAccountRequestDTO:

    def __init__(self, account_id: int | None = None, target_email: str | None = None):
        self._account_id = account_id
        self._target_email = target_email
    
    
    @property
    def account_id(self) -> int | None:
        return self._account_id
    
    
    @property
    def target_email(self) -> str | None:
        return self._target_email