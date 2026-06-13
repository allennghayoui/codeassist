from uuid import uuid4


class MockStudentFeedback:
    def __init__(self):
        
        self.student_feedback_id = uuid4().int
        self.feedback_comment = "Straight forward exercise and the \
            instructions were clear."