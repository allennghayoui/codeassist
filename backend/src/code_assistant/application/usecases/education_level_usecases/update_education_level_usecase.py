# Interfaces
from src.code_assistant.application.interfaces.usecase_interface import IUsecase
from src.code_assistant.application.interfaces.repository_interfaces.\
    education_level_repository_interface import IEducationLevelRepository

# DTOs
from src.code_assistant.application.dtos.responses.education_level_response_dtos.\
    update_education_level_response_dto import UpdateEducationLevelResponseDTO
from src.code_assistant.application.dtos.requests.education_level_request_dtos.\
    update_education_level_request_dto import UpdateEducationLevelRequestDTO

# Exceptions
from src.code_assistant.domain.exceptions import NoRecordFound


class UpdateEducationLevelUsecase(
        IUsecase[UpdateEducationLevelRequestDTO, UpdateEducationLevelResponseDTO]
    ):

    def __init__(self, education_level_repository: IEducationLevelRepository):
        self._repository = education_level_repository


    async def execute(
            self, usecase_request: UpdateEducationLevelRequestDTO
        ) -> UpdateEducationLevelResponseDTO:

        education_level = await self._repository.update_education_level(
            education_level_id=usecase_request.education_level_id,
            institution_id=usecase_request.institution_id,
            name=usecase_request.name
        )

        if education_level is None:
            raise NoRecordFound("Education level not found")

        return UpdateEducationLevelResponseDTO(
            education_level_id=education_level.education_level_id,
            name=education_level.name
        )
