# Interfaces
from src.code_assistant.application.interfaces.usecase_interface import IUsecase
from src.code_assistant.application.interfaces.repository_interfaces.\
    lecture_repository_interface import ILectureRepository

# DTOs
from src.code_assistant.application.dtos.requests.lecture_request_dtos.\
    create_lecture_request_dto import CreateLectureRequestDTO
from src.code_assistant.application.dtos.responses.lecture_response_dtos.\
    create_lecture_response_dto import CreateLectureResponseDTO

# Exceptions
from src.code_assistant.domain.exceptions import MissingInformation


class CreateLectureUsecase(
        IUsecase[CreateLectureRequestDTO, CreateLectureResponseDTO]
    ):

    def __init__(self, lecture_repository: ILectureRepository):
        self._repository = lecture_repository


    async def execute(
            self, usecase_request: CreateLectureRequestDTO
        ) -> CreateLectureResponseDTO:

        if not usecase_request:
            raise MissingInformation(
                "Required information to insert a lecture is missing"
            )

        lecture = await self._repository.create_lecture(
            name=usecase_request.name,
            lecture_slides_uri=usecase_request.lecture_slides_uri,
            course_id=usecase_request.course_id
        )

        return CreateLectureResponseDTO(
            lecture_id=lecture.lecture_id,
            name=lecture.name,
            lecture_slides_uri=lecture.lecture_slides_uri
        )
