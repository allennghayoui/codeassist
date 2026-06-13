# Interfaces
from src.code_assistant.application.interfaces.usecase_interface import IUsecase
from src.code_assistant.application.interfaces.repository_interfaces.\
    account_repository_interface import IAccountRepository

# DTOs
from src.code_assistant.application.dtos.requests.account_request_dtos.\
    find_one_account_request_dto import FindOneAccountRequestDTO
from src.code_assistant.application.dtos.responses.account_response_dtos.\
    find_one_account_response_dto import FindOneAccountResponseDTO

# Exceptions
from src.code_assistant.domain.exceptions import (
    MissingInformation, NoRecordFound
)


class FindOneAccountUsecase(
        IUsecase[FindOneAccountRequestDTO, FindOneAccountResponseDTO]
    ):

    def __init__(self, account_repository: IAccountRepository):
        self._repository = account_repository


    async def execute(
            self, usecase_request: FindOneAccountRequestDTO
        ) -> FindOneAccountResponseDTO:
        if not usecase_request:
            raise MissingInformation("Missing find-one-account request.")

        if usecase_request.account_id is not None:
            account = await self._repository.find_one_account_by_id(
                account_id=usecase_request.account_id
            )
        elif usecase_request.target_email is not None:
            account = await self._repository.find_one_account_by_email(
                email=usecase_request.target_email
            )
        else:
            raise MissingInformation(
                "Either account_id or target_email must be provided."
            )

        if account is None:
            raise NoRecordFound("Account not found.")

        return FindOneAccountResponseDTO(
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
            chatbot_conversations=account.chatbot_conversations
        )
