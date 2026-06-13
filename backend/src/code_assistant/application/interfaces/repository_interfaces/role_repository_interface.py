from abc import ABC, abstractmethod
from typing import Optional, List

from src.code_assistant.domain.entities.role import Role
from src.code_assistant.domain.entities.permission import Permission


class IRoleRepository(ABC):
    
    @abstractmethod
    async def create_role(self, institution_id: int, name: str,
            permissions: List[Permission]
        ) -> Role:
        ...
    
    
    @abstractmethod
    async def find_one_role(
            self, role_id: int, institution_id: int
        ) -> Role | None:
        ...
    
    
    @abstractmethod
    async def find_all_roles(self, institution_id: int) -> List[Role]:
        ...
    
    
    @abstractmethod
    async def update_role(
            self, role_id: int, institution_id: int, name: str,
            permissions: List[Permission]
        ) -> Optional[Role]:
        ...
    
    
    @abstractmethod
    async def delete_role(self, role_id: int, institution_id: int) -> int:
        ...