# Interfaces
from src.code_assistant.application.interfaces.usecase_interface import IUsecase
from src.code_assistant.application.interfaces.repository_interfaces.\
    role_repository_interface import IRoleRepository

# DTOs
from src.code_assistant.application.dtos.requests.role_request_dtos.\
    update_role_request_dto import UpdateRoleRequestDTO
from src.code_assistant.application.dtos.responses.role_response_dtos.\
    update_role_response_dto import UpdateRoleResponseDTO

# Exceptions
from src.code_assistant.domain.exceptions import (
    MissingInformation, NoRecordFound
)


class UpdateRoleUsecase(
        IUsecase[UpdateRoleRequestDTO, UpdateRoleResponseDTO]
    ):

    def __init__(self, role_repository: IRoleRepository):
        self._repository = role_repository


    async def execute(
            self, usecase_request: UpdateRoleRequestDTO
        ) -> UpdateRoleResponseDTO:

        if not usecase_request:
            raise MissingInformation(
                "Required information to update a role is missing"
            )

        role = await self._repository.update_role(
            role_id=usecase_request.role_id,
            institution_id=usecase_request.institution_id,
            name=usecase_request.name,
            permissions=usecase_request.permissions
        )

        if role is None:
            raise NoRecordFound("Role not found")

        return UpdateRoleResponseDTO(
            role_id=role.role_id,
            name=role.name,
            permissions=role.permissions
        )
