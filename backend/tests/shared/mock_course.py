from uuid import uuid4
from datetime import date

from tests.shared.mock_account import MockAccount
from tests.shared.mock_lecture import MockLecture
from tests.shared.mock_exercise import MockExercise


class MockCourse:
    
    def __init__(self):
        
        self.course_id = uuid4().int
        self.title = "Introduction to Python"
        self.description = "This course introduces the Python programming \
            language."
        self.created_at = date(2024, 2, 16)
        self.instructor = [MockAccount()]
        self.students = [MockAccount()]
        self.lectures = [MockLecture()]
        self.exercises = [MockExercise()]