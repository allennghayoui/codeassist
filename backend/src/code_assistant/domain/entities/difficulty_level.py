class DifficultyLevel:

    def __init__(self, difficulty_level_id: int, name: str):

        self._difficulty_level_id = difficulty_level_id
        self._name = name


    @property
    def difficulty_level_id(self) -> int:
        return self._difficulty_level_id


    @property
    def name(self) -> str:
        return self._name
    @name.setter
    def name(self, new_name: str):
        self._name = new_name
