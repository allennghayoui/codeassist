class FindOneCourseRequestDTO:
    def __init__(self, course_id: int, institution_id: int):
        self._course_id = course_id
        self._institution_id = institution_id


    @property
    def course_id(self) -> int:
        return self._course_id


    @property
    def institution_id(self) -> int:
        return self._institution_id
