# Interfaces
from src.code_assistant.application.interfaces.usecase_interface import IUsecase
from src.code_assistant.application.interfaces.repository_interfaces.\
    education_level_repository_interface import IEducationLevelRepository

# DTOs
from src.code_assistant.application.dtos.responses.education_level_response_dtos.\
    find_all_education_level_response_dto import FindAllEducationLevelResponseDTO
from src.code_assistant.application.dtos.requests.education_level_request_dtos.\
    find_all_education_level_request_dto import FindAllEducationLevelRequestDTO


class FindAllEducationLevelUsecase(
        IUsecase[FindAllEducationLevelRequestDTO, FindAllEducationLevelResponseDTO]
    ):

    def __init__(self, education_level_repository: IEducationLevelRepository):
        self._repository = education_level_repository


    async def execute(
            self, usecase_request: FindAllEducationLevelRequestDTO
        ) -> FindAllEducationLevelResponseDTO:

        all_education_levels = await self._repository.find_all_education_levels(
            usecase_request.institution_id
        )

        return FindAllEducationLevelResponseDTO(all_education_levels)
