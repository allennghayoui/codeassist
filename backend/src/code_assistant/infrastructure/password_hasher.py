import bcrypt
from typing import ByteString

# Interfaces
from src.code_assistant.application.interfaces.password_hasher_interface \
    import IPasswordHasher


class PasswordHasher(IPasswordHasher):

    def hash_password(self, plain_password: str) -> str:

        plain_password_encoded = plain_password.encode('utf-8')

        salt = bcrypt.gensalt()
        hashed_password = bcrypt.hashpw(plain_password_encoded, salt)

        return hashed_password.decode('utf-8')


    def check_password(self, plain_password: str, hashed_password: str) \
        -> bool:

        plain_password_encoded = plain_password.encode("utf-8")
        hashed_password_encoded = hashed_password.encode("utf-8")

        return bcrypt.checkpw(plain_password_encoded, hashed_password_encoded)
