# Interfaces
from src.code_assistant.application.interfaces.usecase_interface import IUsecase
from src.code_assistant.application.interfaces.repository_interfaces.\
    role_repository_interface import IRoleRepository

# DTOs
from src.code_assistant.application.dtos.requests.role_request_dtos.\
    find_one_role_request_dto import FindOneRoleRequestDTO
from src.code_assistant.application.dtos.responses.role_response_dtos.\
    find_one_role_response_dto import FindOneRoleResponseDTO

# Exceptions
from src.code_assistant.domain.exceptions import (
    MissingInformation, NoRecordFound
)


class FindOneRoleUsecase(
        IUsecase[FindOneRoleRequestDTO, FindOneRoleResponseDTO]
    ):

    def __init__(self, role_repository: IRoleRepository):
        self._repository = role_repository


    async def execute(
            self, usecase_request: FindOneRoleRequestDTO
        ) -> FindOneRoleResponseDTO:

        if not usecase_request:
            raise MissingInformation("Missing Role ID.")

        role = await self._repository.find_one_role(
            role_id=usecase_request.role_id,
            institution_id=usecase_request.institution_id,
        )

        if role is None:
            raise NoRecordFound("Role not found")

        return FindOneRoleResponseDTO(
            role_id=role.role_id,
            name=role.name,
            permissions=role.permissions
        )
