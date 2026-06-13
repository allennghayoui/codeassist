from typing import List

from src.code_assistant.application.interfaces.simulator_author_interface import (
    SimulatorAuthorMessage,
)


class GenerateSimulatorCodeRequestDTO:
    def __init__(self, current_code: str, instructor_message: str,
            history: List[SimulatorAuthorMessage]):
        self._current_code = current_code
        self._instructor_message = instructor_message
        self._history = history


    @property
    def current_code(self) -> str:
        return self._current_code


    @property
    def instructor_message(self) -> str:
        return self._instructor_message


    @property
    def history(self) -> List[SimulatorAuthorMessage]:
        return self._history
