from typing import Dict, Any


class CreateSimulatorRequestDTO:

    def __init__(self, institution_id: int, name: str, app_code: str):
        
        self._name = name
        self._app_code = app_code
        self._institution_id = institution_id
    
    
    @property
    def institution_id(self) -> int:
        return self._institution_id
    
    
    @property
    def name(self) -> str:
        return self._name
    
    
    @property
    def app_code(self) -> str:
        return self._app_code