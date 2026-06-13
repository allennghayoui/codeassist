# Interfaces
from src.code_assistant.application.interfaces.usecase_interface import IUsecase
from src.code_assistant.application.interfaces.repository_interfaces.\
    simulator_repository_interface import ISimulatorRepository

# DTOs
from src.code_assistant.application.dtos.requests.simulator_request_dtos.\
    create_simulator_request_dto import CreateSimulatorRequestDTO
from src.code_assistant.application.dtos.responses.simulator_response_dtos.\
    create_simulator_response_dto import CreateSimulatorResponseDTO

# Exceptions
from src.code_assistant.domain.exceptions import MissingInformation


class CreateSimulatorUsecase(
        IUsecase[CreateSimulatorRequestDTO, CreateSimulatorResponseDTO]
    ):

    def __init__(self, simulator_repository: ISimulatorRepository):
        self._repository = simulator_repository


    async def execute(
            self, usecase_request: CreateSimulatorRequestDTO
        ) -> CreateSimulatorResponseDTO:

        if not usecase_request:
            raise MissingInformation(
                "Required information to insert a simulator is missing"
            )

        simulator = await self._repository.create_simulator(
            name=usecase_request.name,
            app_code=usecase_request.app_code,
            institution_id=usecase_request.institution_id
        )

        return CreateSimulatorResponseDTO(
            simulator_id=simulator.simulator_id,
            name=simulator.name,
            app_code=simulator.app_code
        )
