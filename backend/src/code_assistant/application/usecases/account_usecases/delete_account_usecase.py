# Interfaces
from src.code_assistant.application.interfaces.usecase_interface import IUsecase
from src.code_assistant.application.interfaces.repository_interfaces.\
    account_repository_interface import IAccountRepository

# DTOs
from src.code_assistant.application.dtos.requests.account_request_dtos.\
    delete_account_request_dto import DeleteAccountRequestDTO
from src.code_assistant.application.dtos.responses.account_response_dtos.\
    delete_account_response_dto import DeleteAccountResponseDTO

# Exceptions
from src.code_assistant.domain.exceptions import (
    MissingInformation, NoRecordFound
)


class DeleteAccountUsecase(
        IUsecase[DeleteAccountRequestDTO, DeleteAccountResponseDTO]
    ):

    def __init__(self, account_repository: IAccountRepository):
        self._repository = account_repository


    async def execute(
            self, usecase_request: DeleteAccountRequestDTO
        ) -> DeleteAccountResponseDTO:

        if not usecase_request:
            raise MissingInformation(
                "Account ID required to delete an account is missing"
            )

        account = await self._repository.delete_account(
            account_id=usecase_request.account_id
        )

        if account is None:
            raise NoRecordFound("No account with a matching ID was found")

        return DeleteAccountResponseDTO(account)
