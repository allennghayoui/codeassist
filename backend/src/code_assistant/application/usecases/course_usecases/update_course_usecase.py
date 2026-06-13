# Interfaces
from src.code_assistant.application.interfaces.usecase_interface import IUsecase
from src.code_assistant.application.interfaces.repository_interfaces.\
    course_repository_interface import ICourseRepository

# DTOs
from src.code_assistant.application.dtos.requests.course_request_dtos.\
    update_course_request_dto import UpdateCourseRequestDTO
from src.code_assistant.application.dtos.responses.course_response_dtos.\
    update_course_response_dto import UpdateCourseResponseDTO

# Exceptions
from src.code_assistant.domain.exceptions import (
    MissingInformation, NoRecordFound
)


class UpdateCourseUsecase(
        IUsecase[UpdateCourseRequestDTO, UpdateCourseResponseDTO]
    ):

    def __init__(self, course_repository: ICourseRepository):
        self._repository = course_repository


    async def execute(
            self, usecase_request: UpdateCourseRequestDTO
        ) -> UpdateCourseResponseDTO:

        if not usecase_request:
            raise MissingInformation(
                "Required information to update a course is missing"
            )

        course = await self._repository.update_course(
            course_id=usecase_request.course_id,
            title=usecase_request.title,
            description=usecase_request.description,
            created_at=usecase_request.created_at,
            instructor_email=usecase_request.instructor_email,
            student_emails=usecase_request.student_emails,
            institution_id=usecase_request.institution_id,
        )

        if course is None:
            raise NoRecordFound("Course not found")

        return UpdateCourseResponseDTO(
            course_id=course.course_id,
            title=course.title,
            description=course.description,
            created_at=course.created_at,
            instructor=course.instructor,
            students=course.students,
            exercises=course.exercises,
            lectures=course.lectures,
            student_emails=course.student_emails
        )
