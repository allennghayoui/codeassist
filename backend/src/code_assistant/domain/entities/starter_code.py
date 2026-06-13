from src.code_assistant.domain.exceptions import MissingInformation


class StarterCode:

    def __init__(self, code: str, editable_lines: str | None = None):

        if code is None:
            raise MissingInformation(
                "StarterCode missing required field(s): code"
            )

        self._code = code
        self._editable_lines = editable_lines


    @property
    def code(self) -> str:
        return self._code
    @code.setter
    def code(self, new_code: str):
        self._code = new_code


    @property
    def editable_lines(self) -> str | None:
        return self._editable_lines
    @editable_lines.setter
    def editable_lines(self, new_editable_lines: str):
        self._editable_lines = new_editable_lines
