from uuid import uuid4


class MockEducationLevel:
    def __init__(self):
        
        self._education_level_id = uuid4().int
        self._name = "Undergraduate - Senior"