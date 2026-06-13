# Interfaces
from src.code_assistant.application.interfaces.usecase_interface import IUsecase
from src.code_assistant.application.interfaces.repository_interfaces.\
    education_level_repository_interface import IEducationLevelRepository

# DTOs
from src.code_assistant.application.dtos.responses.education_level_response_dtos.\
    create_education_level_response_dto import CreateEducationLevelResponseDTO
from src.code_assistant.application.dtos.requests.education_level_request_dtos.\
    create_education_level_request_dto import CreateEducationLevelRequestDTO


class CreateEducationLevelUsecase(
        IUsecase[CreateEducationLevelRequestDTO, CreateEducationLevelResponseDTO]
    ):

    def __init__(self, education_level_repository: IEducationLevelRepository):
        self._repository = education_level_repository


    async def execute(
            self, usecase_request: CreateEducationLevelRequestDTO
        ) -> CreateEducationLevelResponseDTO:

        education_level = await self._repository.create_education_level(
            usecase_request.institution_id,
            name=usecase_request.name
        )

        return CreateEducationLevelResponseDTO(
            education_level_id=education_level.education_level_id,
            name=education_level.name
        )
