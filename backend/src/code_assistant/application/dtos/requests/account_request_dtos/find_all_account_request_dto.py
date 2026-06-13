class FindAllAccountRequestDTO:
    def __init__(self, target_institution_id: int, page: int,
            sort_id: str | None, sort_direction: str | None,
            accounts_per_page: int, left_edge: int,
            left_current: int, right_edge: int, right_current: int,
            name: str | None = None, role: str | None = None
        ):

        self._target_institution_id = target_institution_id
        self._page = page
        self._accounts_per_page = accounts_per_page
        self._left_edge = left_edge
        self._left_current = left_current
        self._right_edge = right_edge
        self._right_current = right_current
        self._sort_id = sort_id
        self._sort_direction = sort_direction
        self._name = name
        self._role = role


    @property
    def page(self) -> int:
        return self._page


    @property
    def accounts_per_page(self) -> int:
        return self._accounts_per_page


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
    def target_institution_id(self) -> int:
        return self._target_institution_id


    @property
    def sort_id(self) -> str | None:
        return self._sort_id


    @property
    def sort_direction(self) -> str | None:
        return self._sort_direction


    @property
    def name(self) -> str | None:
        return self._name


    @property
    def role(self) -> str | None:
        return self._role
