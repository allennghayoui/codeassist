# Interfaces
from src.code_assistant.application.interfaces.usecase_interface import IUsecase
from src.code_assistant.application.interfaces.config_cipher_interface import \
    IConfigCipher
from src.code_assistant.application.interfaces.ai_config_validator_interface \
    import IAIConfigValidator
from src.code_assistant.application.interfaces.repository_interfaces.\
    institution_ai_config_repository_interface import \
    IInstitutionAIConfigRepository

# DTOs
from src.code_assistant.application.dtos.requests.institution_request_dtos.\
    set_institution_ai_config_request_dto import \
    SetInstitutionAIConfigRequestDTO
from src.code_assistant.application.dtos.responses.institution_response_dtos.\
    set_institution_ai_config_response_dto import \
    SetInstitutionAIConfigResponseDTO

# Exceptions
from src.code_assistant.domain.exceptions import MissingInformation


class SetInstitutionAIConfigUsecase(
        IUsecase[SetInstitutionAIConfigRequestDTO,
            SetInstitutionAIConfigResponseDTO]
    ):

    def __init__(self, config_repository: IInstitutionAIConfigRepository,
            cipher: IConfigCipher, validator: IAIConfigValidator
        ):

        self._config_repository = config_repository
        self._cipher = cipher
        self._validator = validator


    async def execute(self, usecase_request: SetInstitutionAIConfigRequestDTO
        ) -> SetInstitutionAIConfigResponseDTO:

        if not usecase_request.provider or not usecase_request.model \
            or not usecase_request.api_key:

            raise MissingInformation(
                "Provider, model, and API key are all required."
            )
        
        await self._validator.validate(
            usecase_request.provider,
            usecase_request.model,
            usecase_request.api_key,
        )
        
        api_key_encrypted = self._cipher.encrypt(usecase_request.api_key)

        config = await self._config_repository.upsert_institution_ai_config(
            institution_id=usecase_request.institution_id,
            provider=usecase_request.provider,
            model=usecase_request.model,
            api_key_encrypted=api_key_encrypted,
        )

        return SetInstitutionAIConfigResponseDTO(
            provider=config.provider,
            model=config.model,
            configured=True,
        )