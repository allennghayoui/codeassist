from datetime import datetime, timezone

# Interfaces
from src.code_assistant.application.interfaces.usecase_interface import IUsecase
from src.code_assistant.application.interfaces.repository_interfaces.\
    course_repository_interface import ICourseRepository

# DTOs
from src.code_assistant.application.dtos.requests.course_request_dtos.\
    create_course_request_dto import CreateCourseRequestDTO
from src.code_assistant.application.dtos.responses.course_response_dtos.\
    create_course_response_dto import CreateCourseResponseDTO


class CreateCourseUsecase(
        IUsecase[CreateCourseRequestDTO, CreateCourseResponseDTO]
    ):

    def __init__(self, course_repository: ICourseRepository):
        self._repository = course_repository

    async def execute(
            self, usecase_request: CreateCourseRequestDTO
        ) -> CreateCourseResponseDTO:
        course = await self._repository.create_course(
            institution_id=usecase_request.institution_id,
            title=usecase_request.title,
            description=usecase_request.description,
            created_at=datetime.now(timezone.utc),
            instructor_email=usecase_request.instructor_email,
            student_emails=usecase_request.student_emails
        )

        return CreateCourseResponseDTO(
            course_id=course.course_id,
            title=course.title,
            description=course.description,
            created_at=course.created_at,
            instructor=course.instructor,
            lectures=course.lectures,
            exercises=course.exercises
        )
