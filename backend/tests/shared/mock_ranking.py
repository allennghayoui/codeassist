from tests.shared.mock_student_feedback import MockStudentFeedback
from tests.shared.mock_programming_concept import MockProgrammingConcept


class MockRanking:
    def __init__(self):
        
        self.ranking_value = 5
        self.exercise_feedback = MockStudentFeedback()
        self.programming_concept = MockProgrammingConcept()