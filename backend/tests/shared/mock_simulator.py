from uuid import uuid4


class MockSimulator:
    def __init__(self):
        
        self.simulator_id = uuid4().int
        self.name = "Console"