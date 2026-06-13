class Unauthorized(Exception):
    pass


class DifficultyValueOutOfRangeException(Exception):
    
    def __init__(self, difficulty):
        self.message = f"The difficulty {difficulty} is out of range."
        super().__init__(self.message)


class ExerciseSolutionGradeValueOutOfRange(Exception):
    
    def __init__(self, grade_value):
        self.message = f"The grade {grade_value} is out of range. The grade \
            should be between 0 and the maximum grade."
        super().__init__(self.message)


class ExerciseSolutionMaxGradeOutOfRange(Exception):

    def __init__(self, max_grade_value):
        self.message = f"The maximum grade {max_grade_value} is out of range. \
            The maximum grade should be greater than 0"
        super().__init__(self.message)


class UnchangedPasswordException(Exception):

    def __init__(self):
        self.message = "The new password cannot match the old password."
        super().__init__(self.message)


class MissingInformation(Exception):
    pass


class AlreadyExists(Exception):
    def __init__(self, resource: str | None = None):
        self._resource = resource
    
    
    @property
    def resource(self):
        return self._resource


class NoRecordFound(Exception):

    def __init__(self, resource: str | None = None):
        self._resource = resource
    
    
    @property
    def resource(self):
        return self._resource


class AINotConfigured(Exception):
    pass


class UnsupportedAIProvider(Exception):
    pass


class InvalidAIConfig(Exception):
    pass


class UnsupportedProgrammingLanguage(Exception):
    pass