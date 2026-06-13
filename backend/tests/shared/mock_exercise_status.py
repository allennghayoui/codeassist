from uuid import uuid4


class MockExerciseStatus:
    def __init__(self):
        
        self._exercise_status_id = uuid4().int
        self._name = "Not Submitted"