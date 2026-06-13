from src.code_assistant.domain.exceptions import MissingInformation


class Institution:

    def __init__(self, institution_id: int, name: str):

        missing = [
            field_name for field_name, value in (
                ("institution_id", institution_id),
                ("name", name),
            ) if value is None
        ]
        if missing:
            raise MissingInformation(
                "Institution missing required field(s): " + ", ".join(missing)
            )

        self._institution_id = institution_id
        self._name = name


    @property
    def institution_id(self) -> int:
        return self._institution_id


    @property
    def name(self) -> str:
        return self._name
    @name.setter
    def name(self, new_name: str):
        self._name = new_name
