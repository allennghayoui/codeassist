from enum import Enum

class ExerciseStatus(str, Enum):
    SUBMITTED = "SUBMITTED"
    GRADED = "GRADED"