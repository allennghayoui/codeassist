from abc import ABC, abstractmethod
from typing import List


class IPagination(ABC):
    
    @abstractmethod
    def get_page_numbers(self,
            current_page: int, total_records: int, left_edge: int = 2,
            left_current: int = 2, right_edge: int = 2, right_current: int = 2,
            records_per_page: int = 10
        ) -> List[int]:
        ...