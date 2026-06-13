# Interfaces
from src.code_assistant.application.interfaces.usecase_interface import IUsecase
from src.code_assistant.application.interfaces.repository_interfaces.\
    institution_ai_config_repository_interface import \
    IInstitutionAIConfigRepository

# DTOs
from src.code_assistant.application.dtos.requests.institution_request_dtos.\
    get_institution_ai_config_request_dto import \
    GetInstitutionAIConfigRequestDTO
from src.code_assistant.application.dtos.responses.institution_response_dtos.\
    get_institution_ai_config_response_dto import \
    GetInstitutionAIConfigResponseDTO


class GetInstitutionAIConfigUsecase(
        IUsecase[GetInstitutionAIConfigRequestDTO,
            GetInstitutionAIConfigResponseDTO]
    ):

    def __init__(self, config_repository: IInstitutionAIConfigRepository):
        self._config_repository = config_repository


    async def execute(self, usecase_request: GetInstitutionAIConfigRequestDTO
        ) -> GetInstitutionAIConfigResponseDTO:

        config = await self._config_repository.find_one_institution_ai_config(
            institution_id=usecase_request.institution_id
        )

        if config is None:
            return GetInstitutionAIConfigResponseDTO(configured=False)

        return GetInstitutionAIConfigResponseDTO(
            configured=True,
            provider=config.provider,
            model=config.model,
        )
