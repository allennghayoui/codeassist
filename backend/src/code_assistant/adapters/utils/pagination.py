from src.code_assistant.adapters.interfaces.pagination_interface import IPagination


class Pagination(IPagination):
    
    def __init__(self):
        pass
    
    
    def get_page_numbers(self,
            current_page: int, total_records: int, left_edge: int = 2,
            left_current: int = 2, right_edge: int = 2, right_current: int = 2,
            records_per_page: int = 10
        ):
        
        page_numbers = []
        
        if records_per_page <= total_records:
            total_pages = total_records // records_per_page
        else:
            total_pages = 1
        
        pages_end = total_pages + 1
        
        if pages_end == 1:
            return page_numbers
        
        left_end = min(1 + left_edge, pages_end)
        
        page_numbers.extend(range(1, left_end))

        if left_end == pages_end:
            return page_numbers

        mid_start = max(left_end, current_page - left_current)
        mid_end = min(current_page + right_current + 1, pages_end)

        if mid_start - left_end > 0:
            
            page_numbers.append(None)

        
        page_numbers.extend(range(mid_start, mid_end))

        if mid_end == pages_end:
            return page_numbers

        right_start = max(mid_end, pages_end - right_edge)

        if right_start - mid_end > 0:
            
            page_numbers.append(None)

        
        page_numbers.extend(range(right_start, pages_end))
        
        return page_numbers