# Interfaces
from src.code_assistant.application.interfaces.usecase_interface import IUsecase
from src.code_assistant.application.interfaces.repository_interfaces.\
    role_repository_interface import IRoleRepository

# DTOs
from src.code_assistant.application.dtos.requests.role_request_dtos.\
    delete_role_request_dto import DeleteRoleRequestDTO
from src.code_assistant.application.dtos.responses.role_response_dtos.\
    delete_role_response_dto import DeleteRoleResponseDTO

# Exceptions
from src.code_assistant.domain.exceptions import (
    MissingInformation, NoRecordFound
)


class DeleteRoleUsecase(
        IUsecase[DeleteRoleRequestDTO, DeleteRoleResponseDTO]
    ):

    def __init__(self, role_repository: IRoleRepository):
        self._repository = role_repository


    async def execute(
            self, usecase_request: DeleteRoleRequestDTO
        ) -> DeleteRoleResponseDTO:

        if not usecase_request:
            raise MissingInformation(
                "Role ID required to delete a role is missing"
            )

        deleted_role_id = await self._repository.delete_role(
            role_id=usecase_request.role_id,
            institution_id=usecase_request.institution_id,
        )

        if deleted_role_id is None:
            raise NoRecordFound("Role not found")

        return DeleteRoleResponseDTO(deleted_role_id)
