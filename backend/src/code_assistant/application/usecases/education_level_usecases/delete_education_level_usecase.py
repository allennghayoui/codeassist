# Interfaces
from src.code_assistant.application.interfaces.usecase_interface import IUsecase
from src.code_assistant.application.interfaces.repository_interfaces.\
    education_level_repository_interface import IEducationLevelRepository

# DTOs
from src.code_assistant.application.dtos.requests.education_level_request_dtos.\
    delete_education_level_request_dto import DeleteEducationLevelRequestDTO
from src.code_assistant.application.dtos.responses.education_level_response_dtos.\
    delete_education_level_response_dto import DeleteEducationLevelResponseDTO

# Exceptions
from src.code_assistant.domain.exceptions import (
    MissingInformation, NoRecordFound
)


class DeleteEducationLevelUsecase(
        IUsecase[DeleteEducationLevelRequestDTO, DeleteEducationLevelResponseDTO]
    ):

    def __init__(self, education_level_repository: IEducationLevelRepository):
        self._repository = education_level_repository


    async def execute(
            self, usecase_request: DeleteEducationLevelRequestDTO
        ) -> DeleteEducationLevelResponseDTO:

        if not usecase_request:
            raise MissingInformation(
                "Education level ID required to delete an education level is missing"
            )

        deleted_education_level_id = await self._repository.delete_education_level(
            education_level_id=usecase_request.education_level_id,
            institution_id=usecase_request.institution_id,
        )

        if deleted_education_level_id is None:
            raise NoRecordFound("Education level not found")

        return DeleteEducationLevelResponseDTO(deleted_education_level_id)
