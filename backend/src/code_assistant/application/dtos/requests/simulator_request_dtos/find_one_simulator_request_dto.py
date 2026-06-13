class FindOneSimulatorRequestDTO:

    def __init__(self, simulator_id: int, institution_id: int):
        self._simulator_id = simulator_id
        self._institution_id = institution_id
    
    
    @property
    def simulator_id(self) -> int:
        return self._simulator_id
    
    
    @property
    def institution_id(self) -> int:
        return self._institution_id