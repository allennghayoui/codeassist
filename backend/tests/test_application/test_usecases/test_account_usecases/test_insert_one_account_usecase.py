import unittest
from unittest.mock import AsyncMock, MagicMock
from datetime import date, datetime

from src.code_assistant.application.usecases.account_usecases.\
    create_account_usecase import CreateAccountUsecase
from src.code_assistant.application.dtos.requests.account_request_dtos.\
    create_account_request_dto import CreateAccountRequestDTO


class TestCreateAccountUsecase(unittest.IsolatedAsyncioTestCase):

    def setUp(self):
        self.repo = AsyncMock()
        self.hasher = MagicMock()
        self.hasher.hash_password.return_value = "HASHED"
        self.account = MagicMock()


    def _usecase(self) -> CreateAccountUsecase:
        return CreateAccountUsecase(self.repo, self.hasher)


    def _request(self, password: str = "plaintext"
        ) -> CreateAccountRequestDTO:
        return CreateAccountRequestDTO(
            first_name="Allen", last_name="Nghayoui",
            date_of_birth=date(2003, 7, 5), email="allen@email.com",
            password=password, password_reset_required=False,
            created_at=datetime(2024, 2, 14, 16, 43), institution_id=1,
            education_level_name="Undergraduate", role_name="student",
        )


    async def test_hashes_password_before_persisting(self):
        self.repo.create_account.return_value = self.account

        await self._usecase().execute(self._request(password="plaintext"))

        self.hasher.hash_password.assert_called_once_with("plaintext")
        passed = self.repo.create_account.call_args.kwargs
        self.assertEqual(passed["hashed_password"], "HASHED")
        self.assertNotIn("plaintext", passed.values())


    async def test_returns_create_response_dto(self):
        self.repo.create_account.return_value = self.account

        result = await self._usecase().execute(self._request())

        self.assertIs(result.account_id, self.account.account_id)
        self.assertIs(result.email, self.account.email)


if __name__ == "__main__":
    unittest.main()
