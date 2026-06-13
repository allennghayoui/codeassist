# Interfaces
from src.code_assistant.application.interfaces.usecase_interface import IUsecase
from src.code_assistant.application.interfaces.repository_interfaces.\
    simulator_repository_interface import ISimulatorRepository

# DTOs
from src.code_assistant.application.dtos.requests.simulator_request_dtos.\
    find_one_simulator_request_dto import FindOneSimulatorRequestDTO
from src.code_assistant.application.dtos.responses.simulator_response_dtos.\
    find_one_simulator_response_dto import FindOneSimulatorResponseDTO

from src.code_assistant.domain.exceptions import (
    MissingInformation, NoRecordFound
)


class FindOneSimulatorUsecase(
        IUsecase[FindOneSimulatorRequestDTO, FindOneSimulatorResponseDTO]
    ):

    def __init__(self, simulator_repository: ISimulatorRepository):
        self._repository = simulator_repository


    async def execute(
            self, usecase_request: FindOneSimulatorRequestDTO
        ) -> FindOneSimulatorResponseDTO:

        if not usecase_request:
            raise MissingInformation("Missing Simulator ID.")

        simulator = await self._repository.find_one_simulator(
            simulator_id=usecase_request.simulator_id,
            institution_id=usecase_request.institution_id,
        )

        if simulator is None:
            raise NoRecordFound("Simulator not found")

        return FindOneSimulatorResponseDTO(
            simulator_id=simulator.simulator_id,
            name=simulator.name,
            app_code=simulator.app_code
        )
