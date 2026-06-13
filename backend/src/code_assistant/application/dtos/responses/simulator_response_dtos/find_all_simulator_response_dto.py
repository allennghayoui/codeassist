from typing import List

from src.code_assistant.domain.entities.simulator import Simulator


class FindAllSimulatorResponseDTO:

    def __init__(self, all_simulators: List[Simulator]):
        self._all_simulators = all_simulators
    
    
    @property
    def all_simulators(self) -> List[Simulator]:
        return self._all_simulators