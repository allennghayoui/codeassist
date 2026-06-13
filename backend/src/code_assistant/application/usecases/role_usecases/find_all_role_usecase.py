# Interfaces
from src.code_assistant.application.interfaces.usecase_interface import IUsecase
from src.code_assistant.application.interfaces.repository_interfaces.\
    role_repository_interface import IRoleRepository

# DTOs
from src.code_assistant.application.dtos.responses.role_response_dtos.\
    find_all_role_response_dto import FindAllRoleResponseDTO
from src.code_assistant.application.dtos.requests.role_request_dtos.\
    find_all_role_request_dto import FindAllRoleRequestDTO


class FindAllRoleUsecase(
        IUsecase[FindAllRoleRequestDTO, FindAllRoleResponseDTO]
    ):

    def __init__(self, role_repository: IRoleRepository):
        self._repository = role_repository


    async def execute(
            self, usecase_request: FindAllRoleRequestDTO
        ) -> FindAllRoleResponseDTO:

        all_roles = await self._repository.find_all_roles(
            institution_id=usecase_request.target_institution_id
        )

        return FindAllRoleResponseDTO(all_roles)
