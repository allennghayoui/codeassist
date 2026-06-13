from uuid import uuid4
from datetime import date, datetime
from bcrypt import hashpw, gensalt

from tests.shared.mock_institution import MockInstitution
from tests.shared.mock_education_level import MockEducationLevel
from tests.shared.mock_role import MockRole


class MockAccount:
    
    def __init__(self):
        
        self.account_id=uuid4().int
        self.first_name="Allen"
        self.last_name="Nghayoui"
        self.date_of_birth=date(2003, 7, 5)
        self.email="allen@email.com"
        self.hashed_password=hashpw(b'somepassword1234', gensalt())
        self.profile_picture_uri=None
        self.profile_biography=None
        self.created_at=datetime.fromisoformat("2024-02-14 16:43:00")
        
        self.institution=MockInstitution()
        
        self.education_level=MockEducationLevel()
        
        self.role=MockRole()
        
        self.instructor_courses=None
        self.student_courses=None
        self.exercise_solution=None
        self.chatbot_conversation=None
