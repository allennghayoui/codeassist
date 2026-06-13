# Interfaces
from src.code_assistant.application.interfaces.usecase_interface import IUsecase
from src.code_assistant.application.interfaces.repository_interfaces.\
    simulator_repository_interface import ISimulatorRepository

# DTOs
from src.code_assistant.application.dtos.requests.simulator_request_dtos.\
    find_all_simulator_request_dto import FindAllSimulatorRequestDTO
from src.code_assistant.application.dtos.responses.simulator_response_dtos.\
    find_all_simulator_response_dto import FindAllSimulatorResponseDTO


class FindAllSimulatorUsecase(
        IUsecase[FindAllSimulatorRequestDTO, FindAllSimulatorResponseDTO]
    ):

    def __init__(self, simulator_repository: ISimulatorRepository):
        self._repository = simulator_repository


    async def execute(
            self, usecase_request: FindAllSimulatorRequestDTO
        ) -> FindAllSimulatorResponseDTO:

        all_simulators = await self._repository.find_all_simulators(
            institution_id=usecase_request.institution_id
        )

        return FindAllSimulatorResponseDTO(all_simulators)
