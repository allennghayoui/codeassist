# Interfaces
from src.code_assistant.application.interfaces.usecase_interface import IUsecase
from src.code_assistant.application.interfaces.simulator_author_interface import (
    ISimulatorAuthor, SimulatorAuthorRequest,
)

# DTOs
from src.code_assistant.application.dtos.requests.simulator_request_dtos.\
    generate_simulator_code_request_dto import GenerateSimulatorCodeRequestDTO
from src.code_assistant.application.dtos.responses.simulator_response_dtos.\
    generate_simulator_code_response_dto import GenerateSimulatorCodeResponseDTO

# Exceptions
from src.code_assistant.domain.exceptions import MissingInformation


class GenerateSimulatorCodeUsecase(
        IUsecase[
            GenerateSimulatorCodeRequestDTO,
            GenerateSimulatorCodeResponseDTO,
        ]
    ):

    def __init__(self, author: ISimulatorAuthor):
        self._author = author


    async def execute(
            self, usecase_request: GenerateSimulatorCodeRequestDTO
        ) -> GenerateSimulatorCodeResponseDTO:
        if not usecase_request:
            raise MissingInformation(
                "Missing simulator-code generation request."
            )

        author_request = SimulatorAuthorRequest(
            current_code=usecase_request.current_code,
            instructor_message=usecase_request.instructor_message,
            history=usecase_request.history,
        )

        result = await self._author.generate(author_request)

        return GenerateSimulatorCodeResponseDTO(
            message=result.message,
            updated_code=result.updated_code,
        )
