class DeleteSimulatorResponseDTO:

    def __init__(self, simulator_id: int):
        self._simulator_id = simulator_id
    
    
    @property
    def simulator_id(self) -> int:
        return self._simulator_id