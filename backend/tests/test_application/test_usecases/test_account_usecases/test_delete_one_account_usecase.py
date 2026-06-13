import unittest
from unittest.mock import AsyncMock

from src.code_assistant.application.usecases.account_usecases.\
    delete_account_usecase import DeleteAccountUsecase
from src.code_assistant.application.dtos.requests.account_request_dtos.\
    delete_account_request_dto import DeleteAccountRequestDTO
from src.code_assistant.domain.exceptions import NoRecordFound


class TestDeleteAccountUsecase(unittest.IsolatedAsyncioTestCase):

    def setUp(self):
        self.repo = AsyncMock()


    def _usecase(self) -> DeleteAccountUsecase:
        return DeleteAccountUsecase(self.repo)


    async def test_deletes_and_returns_id(self):
        self.repo.delete_account.return_value = 42

        result = await self._usecase().execute(
            DeleteAccountRequestDTO(account_id=42)
        )

        self.repo.delete_account.assert_awaited_once_with(account_id=42)
        self.assertEqual(result.account_id, 42)


    async def test_account_not_found_raises_no_record(self):
        self.repo.delete_account.return_value = None

        with self.assertRaises(NoRecordFound):
            await self._usecase().execute(
                DeleteAccountRequestDTO(account_id=1)
            )


if __name__ == "__main__":
    unittest.main()
