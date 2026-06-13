# DB Model
from src.code_assistant.infrastructure.db_config import RoleDBModel

# Domain Entity
from src.code_assistant.domain.entities.role import Role
from src.code_assistant.domain.entities.permission import Permission

# DB To Entity Converter Interface
from src.code_assistant.infrastructure.utils.db_to_entity_converter_interface \
    import IDBToEntityConverter


class RoleDBToEntityConverter(
        IDBToEntityConverter[RoleDBModel, Role]
    ):

    @staticmethod
    async def db_to_entity(db_model: RoleDBModel) -> Role:
        link_rows = await db_model.awaitable_attrs.permissions
        return Role(
            role_id=db_model.role_id,
            name=db_model.name,
            permissions=[link.permission for link in link_rows],
        )
