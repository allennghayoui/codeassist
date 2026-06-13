from uuid import uuid4


class MockProgrammingConcept:
    def __init__(self):
        
        self._programming_concept_id = uuid4().int
        self._name = "string interpolation"