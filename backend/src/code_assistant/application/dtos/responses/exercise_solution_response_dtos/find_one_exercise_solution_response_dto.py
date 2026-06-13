from datetime import date

from src.code_assistant.domain.entities.exercise_status import \
    ExerciseStatus


class FindOneExerciseSolutionResponseDTO:
 
    def __init__(self, exercise_solution_id: int, student_name: str,
            exercise_id: int, student_id: int, submitted_on: date,
            exercise_solution_content: str, current_grade: float | None,
            max_grade: float | None, instructor_comments: str | None, 
            exercise_status: ExerciseStatus
        ):
        
        self._exercise_solution_id = exercise_solution_id
        self._exercise_id = exercise_id
        self._student_id = student_id
        self._student_name = student_name
        self._submitted_on = submitted_on
        self._current_grade = current_grade
        self._max_grade = max_grade
        self._exercise_solution_content = exercise_solution_content
        self._instructor_comments = instructor_comments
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
    def student_name(self) -> str:
        return self._student_name
    
    
    @property
    def submitted_on(self) -> date:
        return self._submitted_on
    
    
    @property
    def exercise_solution_content(self) -> str:
        return self._exercise_solution_content
    
    
    @property
    def current_grade(self) -> float | None:
        return self._current_grade
    
    
    @property
    def max_grade(self) -> float | None:
        return self._max_grade
    
    
    @property
    def instructor_comments(self) -> str | None:
        return self._instructor_comments
    
    
    @property
    def exercise_status(self) -> ExerciseStatus:
        return self._exercise_status