# Interfaces
from src.code_assistant.application.interfaces.usecase_interface import IUsecase
from src.code_assistant.application.interfaces.repository_interfaces.\
    lecture_repository_interface import ILectureRepository

# DTOs
from src.code_assistant.application.dtos.requests.lecture_request_dtos.\
    delete_lecture_request_dto import DeleteLectureRequestDTO
from src.code_assistant.application.dtos.responses.lecture_response_dtos.\
    delete_lecture_response_dto import DeleteLectureResponseDTO

# Exceptions
from src.code_assistant.domain.exceptions import (
    MissingInformation, NoRecordFound
)


class DeleteLectureUsecase(
        IUsecase[DeleteLectureRequestDTO, DeleteLectureResponseDTO]
    ):

    def __init__(self, lecture_repository: ILectureRepository):
        self._repository = lecture_repository


    async def execute(
            self, usecase_request: DeleteLectureRequestDTO
        ) -> DeleteLectureResponseDTO:

        if not usecase_request:
            raise MissingInformation(
                "Lecture ID required to delete a lecture is missing"
            )

        deleted_lecture_id = await self._repository.delete_lecture(
            lecture_id=usecase_request.lecture_id
        )

        if deleted_lecture_id is None:
            raise NoRecordFound("Lecture not found")

        return DeleteLectureResponseDTO(deleted_lecture_id)
