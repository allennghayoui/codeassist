# Interfaces
from src.code_assistant.application.interfaces.usecase_interface import IUsecase
from src.code_assistant.application.interfaces.repository_interfaces.\
    simulator_repository_interface import ISimulatorRepository

# DTOs
from src.code_assistant.application.dtos.requests.simulator_request_dtos.\
    update_simulator_request_dto import UpdateSimulatorRequestDTO
from src.code_assistant.application.dtos.responses.simulator_response_dtos.\
    update_simulator_response_dto import UpdateSimulatorResponseDTO

# Exceptions
from src.code_assistant.domain.exceptions import (
    MissingInformation, NoRecordFound
)


class UpdateSimulatorUsecase(
        IUsecase[UpdateSimulatorRequestDTO, UpdateSimulatorResponseDTO]
    ):

    def __init__(self, simulator_repository: ISimulatorRepository):
        self._repository = simulator_repository


    async def execute(
            self, usecase_request: UpdateSimulatorRequestDTO
        ) -> UpdateSimulatorResponseDTO:

        if not usecase_request:
            raise MissingInformation(
                "Required information to update a simulator is missing"
            )

        simulator = await self._repository.update_simulator(
            simulator_id=usecase_request.simulator_id,
            name=usecase_request.name,
            app_code=usecase_request.app_code,
            institution_id=usecase_request.institution_id
        )

        if simulator is None:
            raise NoRecordFound("Simulator not found")

        return UpdateSimulatorResponseDTO(
            simulator_id=simulator.simulator_id,
            name=simulator.name,
            app_code=simulator.app_code,
            institution_id=simulator.institution_id
        )
