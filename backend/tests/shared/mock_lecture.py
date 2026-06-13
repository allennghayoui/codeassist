"""Module for MockLecture class
"""

from uuid import uuid4


class MockLecture:
    def __init__(self):
        
        self.lecture_id = uuid4().int
        self.lecture_slides_uri = "sample-uri.com/somecourse/lectures"