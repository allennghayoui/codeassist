from typing import Dict, Any


class Simulator:

    def __init__(self, simulator_id: int, name: str, institution_id: int,
            app_code: str
        ):

        self._simulator_id = simulator_id
        self._name = name
        self._app_code = app_code
        self._institution_id = institution_id


    @property
    def simulator_id(self) -> int:
        return self._simulator_id


    @property
    def institution_id(self) -> int:
        return self._institution_id


    @property
    def name(self) -> str:
        return self._name
    @name.setter
    def name(self, new_name: str):
        self._name = new_name


    @property
    def app_code(self) -> str:
        return self._app_code
    @app_code.setter
    def app_code(self, new_app_code: str):
        self._app_code = new_app_code
