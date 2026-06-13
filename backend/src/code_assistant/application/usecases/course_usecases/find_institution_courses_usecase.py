from typing import Dict

# Interfaces
from src.code_assistant.application.interfaces.usecase_interface import IUsecase
from src.code_assistant.application.interfaces.repository_interfaces.\
    course_repository_interface import ICourseRepository

# DTOs
from src.code_assistant.application.dtos.requests.course_request_dtos.\
    find_institution_courses_request_dto import FindInstitutionCoursesRequestDTO
from src.code_assistant.application.dtos.responses.course_response_dtos.\
    find_institution_courses_response_dto import FindInstitutionCoursesResponseDTO


class FindInstitutionCoursesUsecase(
        IUsecase[
            FindInstitutionCoursesRequestDTO,
            FindInstitutionCoursesResponseDTO,
        ]
    ):

    def __init__(self, course_repository: ICourseRepository):
        self._repository = course_repository


    def _build_filter_constraint(self, title: str | None,
            instructor_name: str | None
        ) -> Dict[str, object] | None:

        if title is None and instructor_name is None:
            return None

        filter_constraint: Dict[str, object] = {
            "title": title if title else '',
            "instructor_name": instructor_name if instructor_name else ''
        }

        return filter_constraint


    async def execute(
            self, usecase_request: FindInstitutionCoursesRequestDTO
        ) -> FindInstitutionCoursesResponseDTO:

        filter_constraint = self._build_filter_constraint(
            title=usecase_request.title,
            instructor_name=usecase_request.instructor_name
        )

        assert usecase_request.institution_id is not None
        assert usecase_request.page is not None
        paginated_courses, courses_count = await self._repository.find_institution_courses(
            institution_id=usecase_request.institution_id,
            page=usecase_request.page,
            courses_per_page=usecase_request.courses_per_page,
            sort_id=usecase_request.sort_id,
            sort_direction=usecase_request.sort_direction,
            filter_constraint=filter_constraint
        )

        return FindInstitutionCoursesResponseDTO(
            all_courses=paginated_courses,
            page=usecase_request.page,
            total_courses=courses_count,
            left_edge=usecase_request.left_edge,
            left_current=usecase_request.left_current,
            right_edge=usecase_request.right_edge,
            right_current=usecase_request.right_current,
            courses_per_page=usecase_request.courses_per_page
        )
