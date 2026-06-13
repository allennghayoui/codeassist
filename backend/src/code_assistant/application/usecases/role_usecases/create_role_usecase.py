# Interfaces
from src.code_assistant.application.interfaces.usecase_interface import IUsecase
from src.code_assistant.application.interfaces.repository_interfaces.\
    role_repository_interface import IRoleRepository

# DTOs
from src.code_assistant.application.dtos.requests.role_request_dtos.\
    create_role_request_dto import CreateRoleRequestDTO
from src.code_assistant.application.dtos.responses.role_response_dtos.\
    create_role_response_dto import CreateRoleResponseDTO

# Exceptions
from src.code_assistant.domain.exceptions import MissingInformation


class CreateRoleUsecase(
        IUsecase[CreateRoleRequestDTO, CreateRoleResponseDTO]
    ):

    def __init__(self, role_repository: IRoleRepository):
        self._repository = role_repository


    async def execute(
            self, usecase_request: CreateRoleRequestDTO
        ) -> CreateRoleResponseDTO:

        if not usecase_request:
            raise MissingInformation(
                "Required information to insert a role is missing"
            )

        role = await self._repository.create_role(
            institution_id=usecase_request.institution_id,
            name=usecase_request.name,
            permissions=usecase_request.permissions
        )

        return CreateRoleResponseDTO(
            role_id=role.role_id,
            name=role.name,
            permissions=role.permissions
        )
