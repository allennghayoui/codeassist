from typing import List

from src.code_assistant.domain.entities.account import Account


class FindAllAccountResponseDTO:

    def __init__(self, paginated_accounts: List[Account], page: int,
            total_accounts: int, left_edge: int, left_current: int,
            right_edge: int, right_current: int, accounts_per_page: int
        ):
        
        self._paginated_accounts = paginated_accounts
        self._page = page
        self._total_accounts = total_accounts
        self._left_edge = left_edge
        self._left_current = left_current
        self._right_edge = right_edge
        self._right_current = right_current
        self._accounts_per_page = accounts_per_page
    
    
    @property
    def paginated_accounts(self) -> List[Account]:
        return self._paginated_accounts
    
    
    @property
    def accounts_per_page(self) -> int:
        return self._accounts_per_page
    
    
    @property
    def page(self) -> int:
        return self._page
    
    
    @property
    def total_accounts(self) -> int:
        return self._total_accounts
    
    
    @property
    def left_edge(self) -> int:
        return self._left_edge
    
    
    @property
    def left_current(self) -> int:
        return self._left_current
    
    
    @property
    def right_edge(self) -> int:
        return self._right_edge
    
    
    @property
    def right_current(self) -> int:
        return self._right_current