from src.code_assistant.domain.exceptions import NoRecordFound


class TenantGuard:

    @staticmethod
    def assert_same_institution(
            resource_institution_id: int | str,
            session_institution_id: int | str,
        ) -> None:

        if int(resource_institution_id) != int(session_institution_id):
            raise NoRecordFound("Record not found.")
