# Interfaces
from src.code_assistant.application.interfaces.usecase_interface import IUsecase
from src.code_assistant.application.interfaces.repository_interfaces.\
    simulator_repository_interface import ISimulatorRepository

# DTOs
from src.code_assistant.application.dtos.requests.simulator_request_dtos.\
    delete_simulator_request_dto import DeleteSimulatorRequestDTO
from src.code_assistant.application.dtos.responses.simulator_response_dtos.\
    delete_simulator_response_dto import DeleteSimulatorResponseDTO

# Exceptions
from src.code_assistant.domain.exceptions import (
    MissingInformation, NoRecordFound
)


class DeleteSimulatorUsecase(
        IUsecase[DeleteSimulatorRequestDTO, DeleteSimulatorResponseDTO]
    ):

    def __init__(self, simulator_repository: ISimulatorRepository):
        self._repository = simulator_repository


    async def execute(
            self, usecase_request: DeleteSimulatorRequestDTO
        ) -> DeleteSimulatorResponseDTO:

        if not usecase_request:
            raise MissingInformation(
                "Simulator ID required to delete a simulator is missing"
            )

        deleted_simulator_id = await self._repository.delete_simulator(
            simulator_id=usecase_request.simulator_id
        )

        if deleted_simulator_id is None:
            raise NoRecordFound("Simulator not found")

        return DeleteSimulatorResponseDTO(deleted_simulator_id)
