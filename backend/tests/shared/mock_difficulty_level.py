from uuid import uuid4


class MockDifficultyLevel:
    def __init__(self):
        
        self._difficulty_level_id = uuid4().int
        self._name = "Easy"