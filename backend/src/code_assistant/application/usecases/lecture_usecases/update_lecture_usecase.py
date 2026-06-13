# Interfaces
from src.code_assistant.application.interfaces.usecase_interface import IUsecase
from src.code_assistant.application.interfaces.repository_interfaces.\
    lecture_repository_interface import ILectureRepository

# DTOs
from src.code_assistant.application.dtos.requests.lecture_request_dtos.\
    update_lecture_request_dto import UpdateLectureRequestDTO
from src.code_assistant.application.dtos.responses.lecture_response_dtos.\
    update_lecture_response_dto import UpdateLectureResponseDTO

# Exceptions
from src.code_assistant.domain.exceptions import (
    MissingInformation, NoRecordFound
)


class UpdateLectureUsecase(
        IUsecase[UpdateLectureRequestDTO, UpdateLectureResponseDTO]
    ):

    def __init__(self, lecture_repository: ILectureRepository):
        self._repository = lecture_repository


    async def execute(
            self, usecase_request: UpdateLectureRequestDTO
        ) -> UpdateLectureResponseDTO:

        if not usecase_request:
            raise MissingInformation(
                "Required information to update a lecture is missing"
            )

        lecture = await self._repository.update_lecture(
            lecture_id=usecase_request.lecture_id,
            name=usecase_request.name,
            lecture_slides_uri=usecase_request.lecture_slides_uri
        )

        if lecture is None:
            raise NoRecordFound("Lecture not found")

        return UpdateLectureResponseDTO(
            lecture_id=lecture.lecture_id,
            name=lecture.name,
            lecture_slides_uri=lecture.lecture_slides_uri
        )
