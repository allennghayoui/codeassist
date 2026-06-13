from uuid import uuid4

from tests.shared.mock_exercise_status import MockExerciseStatus


class MockExerciseSolution:
    def __init__(self):
        
        self._exercise_solution_id = uuid4().int
        self._grade = 97
        self._max_grade = 100
        
        self._exercise_solution_content = """class Solution:
    def greet_user_with_name(self, name: str):
        ###### WRITE YOUR CODE BELOW ######
        return "Hello " + name + " nice to meet you."
        ###### WRITE YOUR CODE ABOVE ######"""
        
        self._instructor_comments = "Good job on your work but you can \
            use 'f-strings' in Python to use the variable ranking_value inside the \
                string quotes"
        self._exercise_status = MockExerciseStatus()