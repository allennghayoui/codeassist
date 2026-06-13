class FindInstitutionCoursesRequestDTO:
    def __init__(self, account_id: int | None = None,
            institution_id: int | None = None,
            page: int | None = None, courses_per_page: int = 10,
            left_edge: int = 2, left_current: int = 2,
            right_edge: int = 2, right_current: int = 2,
            sort_id: str | None = None, sort_direction: str | None = None,
            title: str | None = None, instructor_name: str | None = None
        ):

        self._account_id = account_id
        self._institution_id = institution_id
        self._page = page
        self._courses_per_page = courses_per_page
        self._left_edge = left_edge
        self._left_current = left_current
        self._right_edge = right_edge
        self._right_current = right_current
        self._sort_id = sort_id
        self._sort_direction = sort_direction
        self._title = title
        self._instructor_name = instructor_name


    @property
    def account_id(self) -> int | None:
        return self._account_id


    @property
    def institution_id(self) -> int | None:
        return self._institution_id


    @property
    def page(self) -> int | None:
        return self._page


    @property
    def courses_per_page(self) -> int:
        return self._courses_per_page


    @property
    def left_edge(self) -> int:
        return self._left_edge


    @property
    def left_current(self) -> int:
        return self._left_current


    @property
    def right_edge(self) -> int:
        return self._right_edge


    @property
    def right_current(self) -> int:
        return self._right_current


    @property
    def sort_id(self) -> str | None:
        return self._sort_id


    @property
    def sort_direction(self) -> str | None:
        return self._sort_direction


    @property
    def title(self) -> str | None:
        return self._title


    @property
    def instructor_name(self) -> str | None:
        return self._instructor_name
