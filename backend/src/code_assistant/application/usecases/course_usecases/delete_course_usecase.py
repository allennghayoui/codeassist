# Interfaces
from src.code_assistant.application.interfaces.usecase_interface import IUsecase
from src.code_assistant.application.interfaces.repository_interfaces.\
    course_repository_interface import ICourseRepository

# DTOs
from src.code_assistant.application.dtos.requests.course_request_dtos.\
    delete_course_request_dto import DeleteCourseRequestDTO
from src.code_assistant.application.dtos.responses.course_response_dtos.\
    delete_course_response_dto import DeleteCourseResponseDTO

# Exceptions
from src.code_assistant.domain.exceptions import NoRecordFound


class DeleteCourseUsecase(
        IUsecase[DeleteCourseRequestDTO, DeleteCourseResponseDTO]
    ):

    def __init__(self, course_repository: ICourseRepository):
        self._repository = course_repository


    async def execute(
            self, usecase_request: DeleteCourseRequestDTO
        ) -> DeleteCourseResponseDTO:

        deleted_course_id = await self._repository.delete_course(
            course_id=usecase_request.course_id,
            institution_id=usecase_request.institution_id,
        )

        if deleted_course_id is None:
            raise NoRecordFound("Course not found")

        return DeleteCourseResponseDTO(course_id=deleted_course_id)
