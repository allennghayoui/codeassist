from uuid import uuid4
from datetime import datetime

from tests.shared.mock_exercise_solution import MockExerciseSolution
from tests.shared.mock_difficulty_level import MockDifficultyLevel
from tests.shared.mock_programming_concept import MockProgrammingConcept
from tests.shared.mock_simulator import MockSimulator
from tests.shared.mock_student_feedback import MockStudentFeedback


class MockExercise:
    def __init__(self):

        self.exercise_id = uuid4().int
        
        self.exercise_given = "Write a program that returns a greeting using \
            the name provided. Your program should display the correct name \
                based on the ranking_value in the name variable."
        
        self.unit_tests = """class TestExerciseSolution(unittest.TestCase):
    
    @classmethod
    def setUpClass(cls):
        cls.solution = ExerciseSolution()
    
    
    def test_solution(self):
        result1 = self.solution.greet_user_with_name("Allen")
        self.assertEqual(result1, "Hello Allen nice to meet you.")
        
        result2 = self.solution.greet_user_with_name("Michel")
        self.assertEqual(result2, "Hello Michel nice to meet you.")"""
        
        self.proposed_solution = """class ExerciseSolution:
    def greet_user_with_name(self, name: str):
        ###### WRITE YOUR CODE BELOW ######
        return "Hello " + name + " nice to meet you."
        ###### WRITE YOUR CODE ABOVE ######"""
        
        self.created_at = datetime.now()
        self.deadline = datetime.strptime("21/11/06 16:30", "%d/%m/%y %H:%M")
        self.exercise_solution = [MockExerciseSolution()]
        self.difficulty_level = MockDifficultyLevel()
        self.programming_concept = [MockProgrammingConcept()]
        self.simulator = MockSimulator()
        self.exercise_feedback = [MockStudentFeedback()]