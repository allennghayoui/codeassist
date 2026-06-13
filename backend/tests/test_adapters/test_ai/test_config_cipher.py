import unittest

from cryptography.fernet import Fernet, InvalidToken

from src.code_assistant.infrastructure.ai.config_cipher import ConfigCipher


class TestConfigCipher(unittest.TestCase):

    def setUp(self):
        self.cipher = ConfigCipher(Fernet.generate_key())
    

    def test_round_trip_recovers_the_secret(self):
        secret = "sk-super-secret-api-key"
        token = self.cipher.encrypt(secret)
        self.assertEqual(self.cipher.decrypt(token), secret)
    

    def test_ciphertext_does_not_contain_plaintext(self):
        secret = "sk-super-secret-api-key"
        token = self.cipher.encrypt(secret)
        self.assertNotIn(secret, token)
    

    def test_each_encryption_is_nondeterministic(self):
        secret = "sk-super-secret-api-key"
        self.assertNotEqual(self.cipher.encrypt(secret), self.cipher.encrypt(secret))
    

    def test_decrypt_with_a_different_key_fails(self):
        token = self.cipher.encrypt("sk-secret")
        other = ConfigCipher(Fernet.generate_key())

        with self.assertRaises(InvalidToken):
            other.decrypt(token)
    