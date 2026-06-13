class GetExerciseFeedbackSummaryRequestDTO:
    
    def __init__(self, exercise_id: int):
        
        self._exercise_id = exercise_id
    
    
    @property
    def exercise_id(self) -> int:
        return self._exercise_id