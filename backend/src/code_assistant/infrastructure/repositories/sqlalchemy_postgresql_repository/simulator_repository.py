from typing import Awaitable, List, Optional, Dict, Any
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError

from sqlalchemy.ext.asyncio import AsyncSession

# Interfaces
from src.code_assistant.application.interfaces.repository_interfaces.\
    simulator_repository_interface import ISimulatorRepository

# Domain Entities
from src.code_assistant.domain.entities.simulator import Simulator

# DB Models
from src.code_assistant.infrastructure.db_config import SimulatorDBModel

# DB To Entity Converter
from src.code_assistant.infrastructure.utils.db_to_entity_converters.\
    simulator_db_to_entity_converter import SimulatorDBToEntityConverter

# Exceptions
from src.code_assistant.domain.exceptions import NoRecordFound


class SimulatorRepository(ISimulatorRepository):

    def __init__(self, db: AsyncSession):
        self._db = db

    async def create_simulator(self, institution_id: int, name: str,
            app_code: str
        ) -> Simulator:
        try:
            simulator = SimulatorDBModel(
                name=name,
                app_code=app_code,
                institution_id=institution_id
            )
            self._db.add(simulator)
            await self._db.commit()
        except Exception:
            await self._db.rollback()
            raise
        else:
            return await SimulatorDBToEntityConverter.db_to_entity(simulator)

    async def find_one_simulator(self, simulator_id: int, institution_id: int
        ) -> Optional[Simulator]:
        simulator = (await self._db.execute(
            select(SimulatorDBModel).filter_by(
                simulator_id=simulator_id, institution_id=institution_id
            )
        )).scalar_one_or_none()

        if simulator is None:
            return None

        return await SimulatorDBToEntityConverter.db_to_entity(simulator)

    async def find_all_simulators(self, institution_id: int) -> List[Simulator]:
        simulators_db = (await self._db.execute(
            select(SimulatorDBModel).filter_by(institution_id=institution_id)
        )).scalars().all()

        simulators = []
        for simulator_db in simulators_db:
            simulators.append(
                await SimulatorDBToEntityConverter.db_to_entity(simulator_db)
            )
        return simulators

    async def update_simulator(self, simulator_id: int, name: str,
            institution_id: int, app_code: str
        ) -> Simulator:
        try:
            simulator = (await self._db.execute(
                select(SimulatorDBModel).filter_by(
                    simulator_id=simulator_id, institution_id=institution_id
                )
            )).scalar_one_or_none()

            if simulator is None:
                raise NoRecordFound("Simulator not found")

            simulator.name = name
            simulator.app_code = app_code

            await self._db.commit()
        except Exception:
            await self._db.rollback()
            raise
        else:
            return await SimulatorDBToEntityConverter.db_to_entity(simulator)

    async def delete_simulator(self, simulator_id: int) -> int:
        try:
            simulator = (await self._db.execute(
                select(SimulatorDBModel).filter_by(simulator_id=simulator_id)
            )).scalar_one_or_none()

            if simulator is None:
                raise NoRecordFound(f"Simulator {simulator_id} not found")

            await self._db.delete(simulator)
            await self._db.commit()
        except Exception:
            await self._db.rollback()
            raise
        else:
            return simulator_id