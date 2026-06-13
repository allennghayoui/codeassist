class RunExerciseSolutionRequestDTO:
    
    def __init__(self, exercise_id: int, exercise_solution_content: str,
            language: str = "python"
        ):

        self._exercise_id = exercise_id
        self._exercise_solution_content = exercise_solution_content
        self._language = language


    @property
    def exercise_id(self) -> int:
        return self._exercise_id


    @property
    def exercise_solution_content(self) -> str:
        return self._exercise_solution_content


    @property
    def language(self) -> str:
        return self._language
