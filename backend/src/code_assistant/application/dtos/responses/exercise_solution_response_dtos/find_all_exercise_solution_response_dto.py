from typing import List

from src.code_assistant.domain.entities.exercise_solution import \
    ExerciseSolution


class FindAllExerciseSolutionResponseDTO:

    def __init__(self, 
            paginated_exercise_solutions: List[ExerciseSolution],
            page: int, total_exercise_solutions: int, left_edge: int,
            left_current: int, right_edge: int, right_current: int,
            exercise_solutions_per_page: int
        ):
        
        self._paginated_exercise_solutions = paginated_exercise_solutions
        self._page = page
        self._total_exercise_solutions = total_exercise_solutions
        self._left_edge = left_edge
        self._left_current = left_current
        self._right_edge = right_edge
        self._right_current = right_current
        self._exercise_solutions_per_page = exercise_solutions_per_page
    
    
    @property
    def paginated_exercise_solutions(self) -> List[ExerciseSolution]:
        return self._paginated_exercise_solutions
    
    
    @property
    def exercise_solutions_per_page(self) -> int:
        return self._exercise_solutions_per_page
    
    
    @property
    def page(self) -> int:
        return self._page
    
    
    @property
    def total_exercise_solutions(self) -> int:
        return self._total_exercise_solutions
    
    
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