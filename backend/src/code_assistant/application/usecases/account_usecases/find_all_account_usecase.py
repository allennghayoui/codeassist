from typing import Dict

# Interfaces
from src.code_assistant.application.interfaces.usecase_interface import IUsecase
from src.code_assistant.application.interfaces.repository_interfaces.\
    account_repository_interface import IAccountRepository

# DTOs
from src.code_assistant.application.dtos.requests.account_request_dtos.\
    find_all_account_request_dto import FindAllAccountRequestDTO
from src.code_assistant.application.dtos.responses.account_response_dtos.\
    find_all_account_response_dto import FindAllAccountResponseDTO

# Exceptions
from src.code_assistant.domain.exceptions import NoRecordFound


class FindAllAccountUsecase(
        IUsecase[FindAllAccountRequestDTO, FindAllAccountResponseDTO]
    ):

    def __init__(self, account_repository: IAccountRepository):
        self._repository = account_repository


    def _build_filter_constraint(self, name: str | None, role: str | None
        ) -> Dict[str, object] | None:

        if name is None and role is None:
            return None

        filter_constraint = {
            "name": name if name is not None else '',
            "role": role.split(',') if role is not None else None
        }

        return filter_constraint


    async def execute(
            self, usecase_request: FindAllAccountRequestDTO
        ) -> FindAllAccountResponseDTO:

        filter_constraint = self._build_filter_constraint(
            name=usecase_request.name,
            role=usecase_request.role
        )

        paginated_accounts, accounts_count = await self._repository.find_all_accounts(
            institution_id=usecase_request.target_institution_id,
            page=usecase_request.page,
            accounts_per_page=usecase_request.accounts_per_page,
            sort_id=usecase_request.sort_id,
            sort_direction=usecase_request.sort_direction,
            filter_constraint=filter_constraint
        )

        if paginated_accounts is None:
            raise NoRecordFound("No accounts were found.")

        return FindAllAccountResponseDTO(
            paginated_accounts=paginated_accounts,
            page=usecase_request.page,
            total_accounts=accounts_count,
            left_edge=usecase_request.left_edge,
            left_current=usecase_request.left_current,
            right_edge=usecase_request.right_edge,
            right_current=usecase_request.right_current,
            accounts_per_page=usecase_request.accounts_per_page
        )
