# Interfaces
from src.code_assistant.application.interfaces.usecase_interface import IUsecase
from src.code_assistant.application.interfaces.repository_interfaces.\
    course_repository_interface import ICourseRepository

# DTOs
from src.code_assistant.application.dtos.requests.course_request_dtos.\
    find_one_course_request_dto import FindOneCourseRequestDTO
from src.code_assistant.application.dtos.responses.course_response_dtos.\
    find_one_course_response_dto import FindOneCourseResponseDTO

# Exceptions
from src.code_assistant.domain.exceptions import (
    MissingInformation, NoRecordFound
)


class FindOneCourseUsecase(
        IUsecase[FindOneCourseRequestDTO, FindOneCourseResponseDTO]
    ):

    def __init__(self, course_repository: ICourseRepository):
        self._repository = course_repository


    async def execute(
            self, usecase_request: FindOneCourseRequestDTO
        ) -> FindOneCourseResponseDTO:

        if not usecase_request:
            raise MissingInformation("Missing Course ID.")

        course = await self._repository.find_one_course(
            course_id=usecase_request.course_id,
            institution_id=usecase_request.institution_id,
        )

        if course is None:
            raise NoRecordFound("Course not found")

        return FindOneCourseResponseDTO(
            course_id=course.course_id,
            title=course.title,
            description=course.description,
            created_at=course.created_at,
            instructor=course.instructor,
            students=course.students,
            lectures=course.lectures,
            exercises=course.exercises
        )
