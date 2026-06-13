from uuid import uuid4

from tests.shared.mock_permission import MockPermission


class MockRole:
    def __init__(self):
        
        self.role_id = uuid4().int
        self.name = "student"
        self.permissions = [MockPermission()]