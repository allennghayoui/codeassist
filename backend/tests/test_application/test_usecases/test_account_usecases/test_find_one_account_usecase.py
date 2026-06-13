import unittest
from unittest.mock import AsyncMock, MagicMock

from src.code_assistant.application.usecases.account_usecases.\
    find_one_account_usecase import FindOneAccountUsecase
from src.code_assistant.application.dtos.requests.account_request_dtos.\
    find_one_account_request_dto import FindOneAccountRequestDTO
from src.code_assistant.domain.exceptions import (
    MissingInformation, NoRecordFound,
)


class TestFindOneAccountUsecase(unittest.IsolatedAsyncioTestCase):

    def setUp(self):
        self.repo = AsyncMock()
        self.account = MagicMock()


    def _usecase(self) -> FindOneAccountUsecase:
        return FindOneAccountUsecase(self.repo)


    async def test_find_by_id_dispatches_to_id_lookup_and_returns_dto(self):
        self.repo.find_one_account_by_id.return_value = self.account

        result = await self._usecase().execute(
            FindOneAccountRequestDTO(account_id=42)
        )

        self.repo.find_one_account_by_id.assert_awaited_once_with(account_id=42)
        self.repo.find_one_account_by_email.assert_not_awaited()
        self.assertIs(result.account_id, self.account.account_id)


    async def test_find_by_email_dispatches_to_email_lookup(self):
        self.repo.find_one_account_by_email.return_value = self.account

        await self._usecase().execute(
            FindOneAccountRequestDTO(target_email="allen@email.com")
        )

        self.repo.find_one_account_by_email.assert_awaited_once_with(
            email="allen@email.com"
        )
        self.repo.find_one_account_by_id.assert_not_awaited()


    async def test_missing_identifiers_raise_missing_information(self):
        with self.assertRaises(MissingInformation):
            await self._usecase().execute(FindOneAccountRequestDTO())


    async def test_account_not_found_raises_no_record(self):
        self.repo.find_one_account_by_id.return_value = None

        with self.assertRaises(NoRecordFound):
            await self._usecase().execute(
                FindOneAccountRequestDTO(account_id=1)
            )


if __name__ == "__main__":
    unittest.main()
