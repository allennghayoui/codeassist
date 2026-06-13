class DeleteAccountResponseDTO:

    def __init__(self, account_id: int):
        self._account_id = account_id
    
    
    @property
    def account_id(self) -> int:
        return self._account_id