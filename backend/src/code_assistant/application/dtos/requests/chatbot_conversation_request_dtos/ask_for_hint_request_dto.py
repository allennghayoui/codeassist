class AskForHintRequestDTO:

    def __init__(self, student_id: int, exercise_id: int, student_code: str,
            student_query: str
        ):

        self._student_id = student_id
        self._exercise_id = exercise_id
        self._student_code = student_code
        self._student_query = student_query


    @property
    def student_id(self) -> int:
        return self._student_id


    @property
    def exercise_id(self) -> int:
        return self._exercise_id


    @property
    def student_code(self) -> str:
        return self._student_code


    @property
    def student_query(self) -> str:
        return self._student_query
