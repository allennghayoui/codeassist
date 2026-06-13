from typing import Any, Dict, cast
# DB Model
from src.code_assistant.infrastructure.db_config import SimulatorDBModel

# Domain Entity
from src.code_assistant.domain.entities.simulator import Simulator

# DB To Entity Converter Interface
from src.code_assistant.infrastructure.utils.db_to_entity_converter_interface \
    import IDBToEntityConverter


class SimulatorDBToEntityConverter(
        IDBToEntityConverter[SimulatorDBModel, Simulator]
    ):
    
    @staticmethod
    async def db_to_entity(db_model: SimulatorDBModel) -> Simulator:
        return Simulator(
            simulator_id=db_model.simulator_id,
            name=db_model.name,
            app_code=cast(str, db_model.app_code),
            institution_id=db_model.institution_id
        )