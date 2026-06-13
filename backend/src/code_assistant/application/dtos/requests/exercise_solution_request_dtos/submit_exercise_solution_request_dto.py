class SubmitExerciseSolutionRequestDTO:
 
    def __init__(self, exercise_solution_content: str, student_id: int,
            exercise_id: int
        ):
        
        self._exercise_solution_content = exercise_solution_content
        self._student_id = student_id
        self._exercise_id = exercise_id
    
    
    @property
    def exercise_solution_content(self) -> str:
        return self._exercise_solution_content
    
    
    @property
    def student_id(self) -> int:
        return self._student_id
    
    
    @property
    def exercise_id(self) -> int:
        return self._exercise_id