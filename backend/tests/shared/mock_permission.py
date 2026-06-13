from uuid import uuid4


class MockPermission:
    def __init__(self):
        
        self._permission_id = uuid4().int
        self._name = "write:exercise_solution"