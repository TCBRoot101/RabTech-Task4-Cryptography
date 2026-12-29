import unittest
import bcrypt

from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from cryptography.hazmat.primitives.asymmetric import rsa, padding
from cryptography.hazmat.primitives import hashes
from cryptography.exceptions import InvalidTag, InvalidSignature


class TestAESGCM(unittest.TestCase):

    def test_encryption_decryption(self):
        key = AESGCM.generate_key(bit_length=256)
        aes = AESGCM(key)
        import os
        nonce = os.urandom(12)
        message = b"RabTech Academy Task 4"

        ciphertext = aes.encrypt(nonce, message, None)
        decrypted = aes.decrypt(nonce, ciphertext, None)

        self.assertEqual(decrypted, message)

    def test_tampered_ciphertext_rejected(self):
        key = AESGCM.generate_key(bit_length=256)
        aes = AESGCM(key)
        nonce = b"123456789012"
        message = b"Secure encryption test"

        ciphertext = bytearray(aes.encrypt(nonce, message, None))
        ciphertext[0] ^= 1

        with self.assertRaises(InvalidTag):
            aes.decrypt(nonce, bytes(ciphertext), None)


class TestRSA(unittest.TestCase):

    def setUp(self):
        self.private_key = rsa.generate_private_key(
            public_exponent=65537,
            key_size=2048
        )
        self.public_key = self.private_key.public_key()
        self.message = b"RabTech Academy Task 4"

    def sign(self, message):
        return self.private_key.sign(
            message,
            padding.PSS(
                mgf=padding.MGF1(hashes.SHA256()),
                salt_length=padding.PSS.MAX_LENGTH
            ),
            hashes.SHA256()
        )

    def test_valid_signature(self):
        signature = self.sign(self.message)

        self.public_key.verify(
            signature,
            self.message,
            padding.PSS(
                mgf=padding.MGF1(hashes.SHA256()),
                salt_length=padding.PSS.MAX_LENGTH
            ),
            hashes.SHA256()
        )

    def test_modified_message_rejected(self):
        signature = self.sign(self.message)

        with self.assertRaises(InvalidSignature):
            self.public_key.verify(
                signature,
                self.message + b" modified",
                padding.PSS(
                    mgf=padding.MGF1(hashes.SHA256()),
                    salt_length=padding.PSS.MAX_LENGTH
                ),
                hashes.SHA256()
            )


class TestBcrypt(unittest.TestCase):

    def test_correct_password(self):
        password = b"SecureTestPassword123"
        hashed = bcrypt.hashpw(password, bcrypt.gensalt(rounds=12))

        self.assertTrue(bcrypt.checkpw(password, hashed))

    def test_incorrect_password(self):
        password = b"SecureTestPassword123"
        hashed = bcrypt.hashpw(password, bcrypt.gensalt(rounds=12))

        self.assertFalse(
            bcrypt.checkpw(b"IncorrectPassword", hashed)
        )


if __name__ == "__main__":
    unittest.main(verbosity=2)

