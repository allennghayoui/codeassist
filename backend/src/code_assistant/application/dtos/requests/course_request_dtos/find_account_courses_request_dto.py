class FindAccountCoursesRequestDTO:
    
    def __init__(self, account_id: int, institution_id: int):
        self._account_id = account_id
        self._institution_id = institution_id


    @property
    def account_id(self) -> int:
        return self._account_id


    @property
    def institution_id(self) -> int:
        return self._institution_id
