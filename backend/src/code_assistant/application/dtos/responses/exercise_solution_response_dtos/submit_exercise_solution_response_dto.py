from src.code_assistant.domain.entities.exercise_status import \
    ExerciseStatus


class SubmitExerciseSolutionResponseDTO:

    def __init__(self, exercise_solution_id: int, student_id: int, exercise_id: int,
            exercise_solution_content: str, exercise_status: ExerciseStatus
        ):
        
        self._exercise_solution_id = exercise_solution_id
        self._student_id = student_id
        self._exercise_id = exercise_id
        self._exercise_solution_content = exercise_solution_content
        self._exercise_status = exercise_status
    
    
    @property
    def exercise_solution_id(self) -> int:
        return self._exercise_solution_id
    
    
    @property
    def exercise_id(self) -> int:
        return self._exercise_id
    
    
    @property
    def student_id(self) -> int:
        return self._student_id
    
    
    @property
    def exercise_solution_content(self) -> str:
        return self._exercise_solution_content
    
    
    @property
    def exercise_status(self) -> ExerciseStatus:
        return self._exercise_status