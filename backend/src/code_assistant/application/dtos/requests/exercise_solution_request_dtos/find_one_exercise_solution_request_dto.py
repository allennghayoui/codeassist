class FindOneExerciseSolutionRequestDTO:
    
    def __init__(self, exercise_id: int | None = None, student_id: int | None = None,
            exercise_solution_id: int | None = None
        ):
        
        self._exercise_solution_id = exercise_solution_id
        self._exercise_id = exercise_id
        self._student_id = student_id
    
    
    @property
    def exercise_solution_id(self) -> int | None:
        return self._exercise_solution_id
    
    
    @property
    def exercise_id(self) -> int | None:
        return self._exercise_id
    
    
    @property
    def student_id(self) -> int | None:
        return self._student_id