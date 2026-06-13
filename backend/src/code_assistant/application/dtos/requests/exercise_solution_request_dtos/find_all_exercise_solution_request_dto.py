class FindAllExerciseSolutionRequestDTO:

    def __init__(self, exercise_id: int, page: int, sort_id: str | None,
            sort_direction: str | None, filters: str | None, exercise_solutions_per_page: int,
            left_edge: int, left_current: int, right_edge: int, right_current: int
        ):
        
        self._exercise_id = exercise_id
        self._page = page
        self._exercise_solutions_per_page = exercise_solutions_per_page
        self._left_edge = left_edge
        self._left_current = left_current
        self._right_edge = right_edge
        self._right_current = right_current
        self._sort_id = sort_id
        self._sort_direction = sort_direction
        self._filters = filters
    
    
    @property
    def exercise_id(self) -> int:
        return self._exercise_id
    
    
    @property
    def page(self) -> int:
        return self._page
    
    
    @property
    def exercise_solutions_per_page(self) -> int:
        return self._exercise_solutions_per_page
    
    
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
    
    
    @property
    def sort_id(self) -> str | None:
        return self._sort_id
    
    
    @property
    def sort_direction(self) -> str | None:
        return self._sort_direction
    
    
    @property
    def filters(self) -> str | None:
        return self._filters