from __future__ import annotations

import os

from cryptography.fernet import Fernet

from src.code_assistant.application.interfaces.config_cipher_interface import \
    IConfigCipher


class ConfigCipher(IConfigCipher):
    _ENV_VAR = "AI_CONFIG_ENCRYPTION_KEY"


    def __init__(self, key: str | bytes):
        self._fernet = Fernet(key)
    

    @classmethod
    def from_env(cls) -> "ConfigCipher":
        key = os.environ.get(cls._ENV_VAR)

        if not key:
            raise RuntimeError(
                f"{cls._ENV_VAR} is not set; cannot encrypt or decrypt AI config secrets."
            ) 
        
        return cls(key)

    
    def encrypt(self, plaintext: str) -> str:
        return self._fernet.encrypt(plaintext.encode()).decode()
    

    def decrypt(self, token: str) -> str:
        return self._fernet.decrypt(token.encode()).decode()
