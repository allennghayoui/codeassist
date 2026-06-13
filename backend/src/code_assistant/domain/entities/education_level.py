from src.code_assistant.domain.exceptions import MissingInformation


class EducationLevel:

    def __init__(self, education_level_id: int, name: str):

        missing = [
            field_name for field_name, value in (
                ("education_level_id", education_level_id),
                ("name", name),
            ) if value is None
        ]
        if missing:
            raise MissingInformation(
                "EducationLevel missing required field(s): " + ", ".join(missing)
            )

        self._education_level_id = education_level_id
        self._name = name


    @property
    def education_level_id(self) -> int:
        return self._education_level_id


    @property
    def name(self) -> str:
        return self._name
    @name.setter
    def name(self, new_name: str):
        self._name = new_name
