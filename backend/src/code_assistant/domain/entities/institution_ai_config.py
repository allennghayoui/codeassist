class InstitutionAIConfig:

    def __init__(self, institution_id: int, provider: str, model: str,
            api_key_encrypted: str,
            institution_ai_config_id: int | None = None
        ):

        self._institution_ai_config_id = institution_ai_config_id
        self._institution_id = institution_id
        self._provider = provider
        self._model = model
        self._api_key_encrypted = api_key_encrypted
    

    @property
    def institution_ai_config_id(self) -> int | None:
        return self._institution_ai_config_id


    @property
    def institution_id(self) -> int:
        return self._institution_id
    

    @property
    def provider(self) -> str:
        return self._provider
    @provider.setter
    def provider(self, new_provider: str):
        self._provider = new_provider
    

    @property
    def model(self) -> str:
        return self._model
    @model.setter
    def model(self, new_model: str):
        self._model = new_model
    

    @property
    def api_key_encrypted(self) -> str:
        return self._api_key_encrypted
    @api_key_encrypted.setter
    def api_key_encrypted(self, new_api_key_encrypted: str):
        self._api_key_encrypted = new_api_key_encrypted
