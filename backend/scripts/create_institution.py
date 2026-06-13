import asyncio

from sqlalchemy import select, func

from src.code_assistant.infrastructure.db_config import SessionLocal
from src.code_assistant.infrastructure.db_config import InstitutionDBModel

async def create_institution(db, name: str) -> int:
    """Create an institution if it doesn't already exist.
    Returns the institution_id either way.
    """

    existing = (await db.execute(
        select(InstitutionDBModel).filter(
            func.upper(InstitutionDBModel.name) == name
        )
    )).scalar_one_or_none()

    if existing is not None:
        print(f"create institution: '{name}' already exists (id={existing.institution_id})")
        return existing.institution_id
    
    institution = InstitutionDBModel(name=name)

    db.add(institution)

    await db.commit()
    print(f"create institution: '{name}' created (id={institution.institution_id})")
    return institution.institution_id


async def main():
    import sys

    if len(sys.argv) < 2:
        print("Usage: python scripts/create_institution.py <institution_name>")
        sys.exit(1)
    

    name = sys.argv[1]

    async with SessionLocal() as db:
        await create_institution(db, name)


if __name__ == "__main__":
    asyncio.run(main())