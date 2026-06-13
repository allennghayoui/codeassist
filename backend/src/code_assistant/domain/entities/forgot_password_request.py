from datetime import datetime

from src.code_assistant.domain.exceptions import MissingInformation


class ForgotPasswordRequest:

    def __init__(self, request_id: str, requested_at: datetime, account_id: int):

        missing = [
            field_name for field_name, value in (
                ("request_id", request_id),
                ("requested_at", requested_at),
                ("account_id", account_id),
            ) if value is None
        ]
        if missing:
            raise MissingInformation(
                "ForgotPasswordRequest missing required field(s): "
                + ", ".join(missing)
            )

        self._request_id = request_id
        self._requested_at = requested_at
        self._account_id = account_id


    @property
    def request_id(self) -> str:
        return self._request_id


    @property
    def requested_at(self) -> datetime:
        return self._requested_at


    @property
    def account_id(self) -> int:
        return self._account_id
