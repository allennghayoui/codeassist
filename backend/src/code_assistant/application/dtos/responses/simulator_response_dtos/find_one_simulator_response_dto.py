from typing import Dict, Any


class FindOneSimulatorResponseDTO:

    def __init__(self, simulator_id: int, name: str,
            app_code: str
        ):
        
        self._simulator_id = simulator_id
        self._name = name
        self._app_code = app_code
    
    
    @property
    def simulator_id(self) -> int:
        return self._simulator_id
    
    
    @property
    def name(self) -> str:
        return self._name
    
    
    @property
    def app_code(self) -> str:
        return self._app_code