from abc import ABC, abstractmethod
from typing import List

from src.code_assistant.domain.entities.simulator import Simulator


class ISimulatorRepository(ABC):
    
    @abstractmethod
    async def create_simulator(self, institution_id: int, name: str,
            app_code: str) -> Simulator:
        ...
    
    
    @abstractmethod
    async def find_one_simulator(self, simulator_id: int, institution_id: int
        ) -> Simulator | None:
        ...
    
    
    @abstractmethod
    async def find_all_simulators(self, institution_id: int
        ) -> List[Simulator]:
        ...
    
    
    @abstractmethod
    async def update_simulator(self, simulator_id: int, name: str, institution_id: int,
            app_code: str) -> Simulator | None:
        ...
    
    
    @abstractmethod
    async def delete_simulator(self, simulator_id: int) -> int:
        ...