class GetInstitutionAIConfigResponseDTO:
    """Current AI-config state for an institution.

    SECURITY: carries only the provider/model and a `configured` flag — never the
    API key. When the institution has no config, `configured` is False and
    provider/model are None.
    """

    def __init__(self, configured: bool, provider: str | None = None,
            model: str | None = None
        ):

        self._configured = configured
        self._provider = provider
        self._model = model


    @property
    def configured(self) -> bool:
        return self._configured


    @property
    def provider(self) -> str | None:
        return self._provider


    @property
    def model(self) -> str | None:
        return self._model
