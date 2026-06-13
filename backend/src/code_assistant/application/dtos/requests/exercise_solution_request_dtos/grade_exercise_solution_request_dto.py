class GradeExerciseSolutionRequestDTO:

    def __init__(self, exercise_solution_id: int, current_grade: float,
            instructor_comments: str, exercise_id: int
        ):
        
        self._exercise_solution_id = exercise_solution_id
        self._exercise_id = exercise_id
        self._current_grade = current_grade
        self._instructor_comments = instructor_comments
    
    
    @property
    def exercise_solution_id(self) -> int:
        return self._exercise_solution_id
    
    
    @property
    def exercise_id(self) -> int:
        return self._exercise_id
    
    
    @property
    def current_grade(self) -> float:
        return self._current_grade
    
    
    @property
    def instructor_comments(self) -> str:
        return self._instructor_comments