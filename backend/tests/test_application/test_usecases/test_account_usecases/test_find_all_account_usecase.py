import unittest
from unittest.mock import AsyncMock, MagicMock

from src.code_assistant.application.usecases.account_usecases.\
    find_all_account_usecase import FindAllAccountUsecase
from src.code_assistant.application.dtos.requests.account_request_dtos.\
    find_all_account_request_dto import FindAllAccountRequestDTO
from src.code_assistant.domain.exceptions import NoRecordFound


class TestFindAllAccountUsecase(unittest.IsolatedAsyncioTestCase):

    def setUp(self):
        self.repo = AsyncMock()
        self.account = MagicMock()


    def _usecase(self) -> FindAllAccountUsecase:
        return FindAllAccountUsecase(self.repo)


    def _request(self, name: str | None = None, role: str | None = None
        ) -> FindAllAccountRequestDTO:
        return FindAllAccountRequestDTO(
            target_institution_id=1, page=1, sort_id=None, sort_direction=None,
            accounts_per_page=10, left_edge=1, left_current=1, right_edge=1,
            right_current=1, name=name, role=role,
        )


    async def test_returns_paginated_response_dto(self):
        self.repo.find_all_accounts.return_value = ([self.account], 3)

        result = await self._usecase().execute(self._request())

        self.assertEqual(result.paginated_accounts, [self.account])
        self.assertEqual(result.total_accounts, 3)
        self.assertEqual(result.page, 1)
        self.assertEqual(result.accounts_per_page, 10)


    async def test_no_records_raises_no_record(self):
        self.repo.find_all_accounts.return_value = (None, 0)

        with self.assertRaises(NoRecordFound):
            await self._usecase().execute(self._request())


    async def test_filter_constraint_passes_name_and_split_roles(self):
        self.repo.find_all_accounts.return_value = ([self.account], 1)

        await self._usecase().execute(
            self._request(name="al", role="student,admin")
        )

        constraint = self.repo.find_all_accounts.call_args.kwargs[
            "filter_constraint"
        ]
        self.assertEqual(constraint, {"name": "al", "role": ["student", "admin"]})


    async def test_no_filter_when_name_and_role_absent(self):
        self.repo.find_all_accounts.return_value = ([self.account], 1)

        await self._usecase().execute(self._request())

        self.assertIsNone(
            self.repo.find_all_accounts.call_args.kwargs["filter_constraint"]
        )


if __name__ == "__main__":
    unittest.main()
