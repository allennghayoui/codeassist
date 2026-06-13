class GenerateSimulatorCodeResponseDTO:
    def __init__(self, message: str, updated_code: str | None = None):
        self._message = message
        self._updated_code = updated_code


    @property
    def message(self) -> str:
        return self._message


    @property
    def updated_code(self) -> str | None:
        return self._updated_code
