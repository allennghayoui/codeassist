# Interfaces
from src.code_assistant.application.interfaces.usecase_interface import IUsecase
from src.code_assistant.application.interfaces.repository_interfaces.\
    lecture_repository_interface import ILectureRepository

# DTOs
from src.code_assistant.application.dtos.requests.lecture_request_dtos.\
    find_one_lecture_request_dto import FindOneLectureRequestDTO
from src.code_assistant.application.dtos.responses.lecture_response_dtos.\
    find_one_lecture_response_dto import FindOneLectureResponseDTO

# Exceptions
from src.code_assistant.domain.exceptions import (
    MissingInformation, NoRecordFound
)


class FindOneLectureUsecase(
        IUsecase[FindOneLectureRequestDTO, FindOneLectureResponseDTO]
    ):

    def __init__(self, lecture_repository: ILectureRepository):
        self._repository = lecture_repository


    async def execute(
            self, usecase_request: FindOneLectureRequestDTO
        ) -> FindOneLectureResponseDTO:

        if not usecase_request:
            raise MissingInformation("Missing Lecture ID.")

        lecture = await self._repository.find_one_lecture(
            lecture_id=usecase_request.lecture_id
        )

        if lecture is None:
            raise NoRecordFound("Lecture not found")

        return FindOneLectureResponseDTO(
            lecture_id=lecture.lecture_id,
            name=lecture.name,
            lecture_slides_uri=lecture.lecture_slides_uri
        )
