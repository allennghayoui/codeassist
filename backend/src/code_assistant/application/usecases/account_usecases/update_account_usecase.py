# Interfaces
from src.code_assistant.application.interfaces.usecase_interface import IUsecase
from src.code_assistant.application.interfaces.repository_interfaces.\
    account_repository_interface import IAccountRepository

# DTOs
from src.code_assistant.application.dtos.requests.account_request_dtos.\
    update_account_request_dto import UpdateAccountRequestDTO
from src.code_assistant.application.dtos.responses.account_response_dtos.\
    update_account_response_dto import UpdateAccountResponseDTO

# Exceptions
from src.code_assistant.domain.exceptions import (
    MissingInformation, NoRecordFound
)


class UpdateAccountUsecase(
        IUsecase[UpdateAccountRequestDTO, UpdateAccountResponseDTO]
    ):

    def __init__(self, account_repository: IAccountRepository):
        self._repository = account_repository


    async def execute(
            self, usecase_request: UpdateAccountRequestDTO
        ) -> UpdateAccountResponseDTO:

        if not usecase_request:
            raise MissingInformation(
                "Required information to update an account is missing"
            )

        account = await self._repository.update_account(
            account_id=usecase_request.account_id,
            first_name=usecase_request.first_name,
            last_name=usecase_request.last_name,
            date_of_birth=usecase_request.date_of_birth,
            email=usecase_request.email,
            education_level=usecase_request.education_level,
            role=usecase_request.role,
            institution=usecase_request.institution,
            profile_picture_uri=usecase_request.profile_picture_uri,
            profile_biography=usecase_request.profile_biography,
        )

        if account is None:
            raise NoRecordFound("Account not found")

        return UpdateAccountResponseDTO(
            account_id=account.account_id,
            first_name=account.first_name,
            last_name=account.last_name,
            date_of_birth=account.date_of_birth,
            email=account.email,
            created_at=account.created_at,
            institution=account.institution,
            education_level=account.education_level,
            role=account.role,
            profile_picture_uri=account.profile_picture_uri,
            profile_biography=account.profile_biography,
            instructor_courses=account.instructor_courses,
            student_courses=account.student_courses,
            exercise_solutions=account.exercise_solutions,
            chatbot_conversations=account.chatbot_conversations,
            password_reset_required=account.password_reset_required
        )
