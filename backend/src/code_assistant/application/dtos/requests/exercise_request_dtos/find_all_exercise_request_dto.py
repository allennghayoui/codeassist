class FindAllExerciseRequestDTO:

    def __init__(self, target_course_id: int):
        self._target_course_id = target_course_id
    
    
    @property
    def target_course_id(self) -> int:
        return self._target_course_id