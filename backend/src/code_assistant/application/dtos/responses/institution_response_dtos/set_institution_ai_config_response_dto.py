class SetInstitutionAIConfigResponseDTO:

    def __init__(self, provider: str, model: str, configured: bool):

        self._provider = provider
        self._model = model
        self._configured = configured
    

    @property
    def provider(self) -> str:
        return self._provider
    

    @property
    def model(self) -> str:
        return self._model


    @property
    def configured(self) -> bool:
        return self._configured