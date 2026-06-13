from uuid import uuid4


class MockInstitution:
    def __init__(self):
        
        self._institution_id = uuid4().int
        self._name = "Notre Dame University - Louaize"