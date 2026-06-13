# Interfaces
from src.code_assistant.application.interfaces.usecase_interface import IUsecase
from src.code_assistant.application.interfaces.repository_interfaces.\
    course_repository_interface import ICourseRepository

# DTOs
from src.code_assistant.application.dtos.requests.course_request_dtos.\
    find_account_courses_request_dto import FindAccountCoursesRequestDTO
from src.code_assistant.application.dtos.responses.course_response_dtos.\
    find_account_courses_response_dto import FindAccountCoursesResponseDTO


class FindAccountCoursesUsecase(
        IUsecase[FindAccountCoursesRequestDTO, FindAccountCoursesResponseDTO]
    ):

    def __init__(self, course_repository: ICourseRepository):
        self._repository = course_repository


    async def execute(
            self, usecase_request: FindAccountCoursesRequestDTO
        ) -> FindAccountCoursesResponseDTO:

        all_courses = await self._repository.find_account_courses(
            account_id=usecase_request.account_id,
            institution_id=usecase_request.institution_id,
        )

        return FindAccountCoursesResponseDTO(all_courses)
