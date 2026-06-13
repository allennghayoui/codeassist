import unittest
from unittest.mock import AsyncMock, MagicMock
from datetime import date, datetime

from src.code_assistant.application.usecases.account_usecases.\
    update_account_usecase import UpdateAccountUsecase
from src.code_assistant.application.dtos.requests.account_request_dtos.\
    update_account_request_dto import UpdateAccountRequestDTO
from src.code_assistant.domain.exceptions import NoRecordFound


class TestUpdateAccountUsecase(unittest.IsolatedAsyncioTestCase):

    def setUp(self):
        self.repo = AsyncMock()
        self.account = MagicMock()


    def _usecase(self) -> UpdateAccountUsecase:
        return UpdateAccountUsecase(self.repo)


    def _request(self) -> UpdateAccountRequestDTO:
        return UpdateAccountRequestDTO(
            account_id=1, first_name="Allen", last_name="Nghayoui",
            date_of_birth=date(2003, 7, 5), email="allen@email.com",
            created_at=datetime(2024, 2, 14, 16, 43),
            institution="NDU", education_level="Undergraduate", role="student",
        )


    async def test_updates_and_returns_dto(self):
        self.repo.update_account.return_value = self.account

        result = await self._usecase().execute(self._request())

        self.repo.update_account.assert_awaited_once()
        self.assertIs(result.account_id, self.account.account_id)


    async def test_account_not_found_raises_no_record(self):
        self.repo.update_account.return_value = None

        with self.assertRaises(NoRecordFound):
            await self._usecase().execute(self._request())


if __name__ == "__main__":
    unittest.main()
