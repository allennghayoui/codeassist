class SetInstitutionAIConfigRequestDTO:

    def __init__(self, institution_id: int,
            provider: str, model: str, api_key: str
        ):

        self._institution_id = institution_id
        self._provider = provider
        self._model = model
        self._api_key = api_key
    

    @property
    def institution_id(self) -> int:
        return self._institution_id


    @property
    def provider(self) -> str:
        return self._provider


    @property
    def model(self) -> str:
        return self._model


    @property
    def api_key(self) -> str:
        return self._api_key