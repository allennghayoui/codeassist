from datetime import datetime, date
from typing import Any, Dict, List, Optional
from sqlalchemy import asc, desc, select, func
from sqlalchemy.ext.asyncio import AsyncSession

# Interfaces
from src.code_assistant.application.interfaces.repository_interfaces.\
    account_repository_interface import IAccountRepository

# Domain Entities
from src.code_assistant.domain.entities.account import Account

# DB Models
from src.code_assistant.infrastructure.db_config import AccountDBModel, \
    EducationLevelDBModel, InstitutionDBModel, RoleDBModel

# DB To Entity Converter
from src.code_assistant.infrastructure.utils.db_to_entity_converters.\
    account_db_to_entity_converter import AccountDBToEntityConverter

# Exceptions
from src.code_assistant.domain.exceptions import (
    MissingInformation, NoRecordFound
)


class AccountRepository(IAccountRepository):

    def __init__(self, db: AsyncSession):
        self._db = db

    async def find_one_account_by_email(self, email: str) -> Optional[Account]:
        query = select(AccountDBModel).filter_by(email=email)
        result = await self._db.execute(query)
        account = result.scalar_one_or_none()

        if account is not None:
            return await AccountDBToEntityConverter.db_to_entity(account)
        return None

    async def find_one_account_by_id(self, account_id: int) -> Optional[Account]:
        query = select(AccountDBModel).filter_by(account_id=account_id)
        result = await self._db.execute(query)
        account = result.scalar_one_or_none()

        if account is not None:
            return await AccountDBToEntityConverter.db_to_entity(account)
        return None

    async def create_account(self, first_name: str, last_name: str,
            date_of_birth: date, email: str, hashed_password: str,
            created_at: datetime, password_reset_required: bool,
            institution_id: int, education_level_name: str, role_name: str
        ) -> Account:

        try:
            institution_query_result = await self._db.execute(
                select(InstitutionDBModel).filter_by(institution_id=institution_id)
            )
            existing_institution = institution_query_result.scalar_one_or_none()
            if existing_institution is None:
                raise NoRecordFound("Institution not found")

            role_query_result = await self._db.execute(
                select(RoleDBModel).filter_by(
                    name=role_name, institution_id=institution_id
                )
            )
            existing_role = role_query_result.scalar_one_or_none()
            if existing_role is None:
                raise NoRecordFound(f'Role "{role_name}" does not exist')

            education_level_query_result = await self._db.execute(
                select(EducationLevelDBModel).filter_by(
                    name=education_level_name, institution_id=institution_id
                )
            )
            existing_education_level = education_level_query_result.scalar_one_or_none()
            if existing_education_level is None:
                raise NoRecordFound(
                    f'Education level "{education_level_name}" does not exist'
                )

            account = AccountDBModel(
                first_name=first_name,
                last_name=last_name,
                date_of_birth=date_of_birth,
                email=email,
                hashed_password=hashed_password,
                created_at=created_at,
                password_reset_required=password_reset_required
            )
            account.institution = existing_institution
            account.role = existing_role
            account.education_level = existing_education_level

            self._db.add(account)
            await self._db.commit()
        except Exception:
            await self._db.rollback()
            raise
        else:
            return await AccountDBToEntityConverter.db_to_entity(account)

    async def reset_password(self, account_id: int, new_password: str) -> None:
        try:
            if new_password is None:
                raise MissingInformation("No new password provided")

            result = await self._db.execute(
                select(AccountDBModel).filter_by(account_id=account_id)
            )
            account = result.scalar_one_or_none()
            if account is None:
                raise NoRecordFound("Account not found")

            account.hashed_password = new_password
            if account.password_reset_required:
                account.password_reset_required = False

            await self._db.commit()
        except Exception:
            await self._db.rollback()
            raise

    async def find_all_accounts(
            self,
            institution_id: int,
            page: int,
            accounts_per_page: int,
            sort_id: str | None,
            sort_direction: str | None,
            filter_constraint: Dict[str, Any] | None = None,
        ) -> tuple[List[Account], int]:

        roles_query_results = await self._db.execute(select(RoleDBModel))
        roles = roles_query_results.scalars().all()
        role_names = [role.name for role in roles]

        name = func.concat(
            AccountDBModel.first_name, ' ', AccountDBModel.last_name
        )

        sortable_columns = {
            "NAME":       name,
            "FIRST_NAME": AccountDBModel.first_name,
            "LAST_NAME":  AccountDBModel.last_name,
            "EMAIL":      AccountDBModel.email,
            "CREATED_AT": AccountDBModel.created_at,
        }
        column = sortable_columns.get((sort_id or "").upper(), name)
        direction = {"ASC": asc, "DESC": desc}.get(
            (sort_direction or "").upper(), asc
        )
        order_by_clause = direction(column)

        base_query = select(
            AccountDBModel,
            name.label("name")
        ).filter(AccountDBModel.institution_id == institution_id)

        count_query = select(
            func.count()
        ).select_from(AccountDBModel).filter(
            AccountDBModel.institution_id == institution_id
        )

        if filter_constraint:
            filter_clauses = [
                name.ilike(f'%{filter_constraint["name"]}%'),
                AccountDBModel.role.has(
                    RoleDBModel.name.in_(
                        filter_constraint["role"]
                            if filter_constraint["role"] is not None
                                else role_names
                    )
                )
            ]
            base_query = base_query.join(AccountDBModel.role).filter(*filter_clauses)
            count_query = count_query.filter(*filter_clauses)

        accounts_query = base_query.order_by(order_by_clause).limit(
            accounts_per_page
        ).offset((page - 1) * accounts_per_page)

        accounts_db = (await self._db.execute(accounts_query)).scalars().all()
        accounts_count = (await self._db.execute(count_query)).scalar_one()

        paginated_accounts = []
        for account_db in accounts_db:
            account = await AccountDBToEntityConverter.db_to_entity(account_db)
            paginated_accounts.append(account)

        return paginated_accounts, accounts_count

    async def update_account(self, account_id: int, first_name: str,
            last_name: str, date_of_birth: date, email: str,
            education_level: str, role: str, institution: str,
            profile_picture_uri: str | None = None,
            profile_biography: str | None = None,
        ) -> Account | None:

        try:
            institution_query_result = await self._db.execute(
                select(InstitutionDBModel).filter_by(name=institution)
            )
            existing_institution = institution_query_result.scalar_one_or_none()
            if existing_institution is None:
                raise NoRecordFound("Institution not found")

            education_level_query_result = await self._db.execute(
                select(EducationLevelDBModel).filter_by(name=education_level)
            )
            existing_education_level = education_level_query_result.scalar_one_or_none()
            if not existing_education_level:
                updated_education_level = EducationLevelDBModel(name=education_level)
                self._db.add(updated_education_level)
            else:
                updated_education_level = existing_education_level

            role_query_result = await self._db.execute(
                select(RoleDBModel).filter_by(name=role)
            )
            existing_role = role_query_result.scalar_one_or_none()
            if existing_role is None:
                raise NoRecordFound("Role not found")

            account_query_result = await self._db.execute(
                select(AccountDBModel).filter_by(account_id=account_id)
            )
            account = account_query_result.scalar_one_or_none()
            if account is None:
                raise NoRecordFound("Account not found")

            account.first_name = first_name
            account.last_name = last_name
            account.date_of_birth = date_of_birth
            account.email = email
            account.profile_picture_uri = profile_picture_uri
            account.profile_biography = profile_biography
            account.institution = existing_institution
            account.education_level = updated_education_level
            account.role = existing_role

            await self._db.commit()
        except Exception:
            await self._db.rollback()
            raise
        else:
            return await AccountDBToEntityConverter.db_to_entity(account)

    async def delete_account(self, account_id: int) -> int:
        try:
            result = await self._db.execute(
                select(AccountDBModel).filter_by(account_id=account_id)
            )
            account = result.scalar_one_or_none()
            if account is None:
                raise NoRecordFound("Account not found")

            await self._db.delete(account)
            await self._db.commit()
        except Exception:
            await self._db.rollback()
            raise
        else:
            return account_id