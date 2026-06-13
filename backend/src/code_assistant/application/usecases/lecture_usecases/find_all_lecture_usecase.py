# Interfaces
from src.code_assistant.application.interfaces.usecase_interface import IUsecase
from src.code_assistant.application.interfaces.repository_interfaces.\
    lecture_repository_interface import ILectureRepository

# DTOs
from src.code_assistant.application.dtos.requests.lecture_request_dtos.\
    find_all_lecture_request_dto import FindAllLectureRequestDTO
from src.code_assistant.application.dtos.responses.lecture_response_dtos.\
    find_all_lecture_response_dto import FindAllLectureResponseDTO

# Exceptions
from src.code_assistant.domain.exceptions import MissingInformation


class FindAllLectureUsecase(
        IUsecase[FindAllLectureRequestDTO, FindAllLectureResponseDTO]
    ):

    def __init__(self, lecture_repository: ILectureRepository):
        self._repository = lecture_repository


    async def execute(
            self, usecase_request: FindAllLectureRequestDTO
        ) -> FindAllLectureResponseDTO:

        if not usecase_request:
            raise MissingInformation("Missing target course ID.")

        all_lectures = await self._repository.find_all_lectures(
            usecase_request.target_course_id
        )

        return FindAllLectureResponseDTO(all_lectures)
