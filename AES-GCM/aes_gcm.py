import os
import json
import base64
import argparse

from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from cryptography.exceptions import InvalidTag


KEY_DIR = "/home/BAZIGAR/RabTech_Task4_Cryptography/AES-GCM/keys"
KEY_FILE = os.path.join(KEY_DIR, "aes256.key")


def generate_key():
    """Generate and securely store an AES-256 key."""

    os.makedirs(KEY_DIR, mode=0o700, exist_ok=True)
    os.chmod(KEY_DIR, 0o700)

    key = AESGCM.generate_key(bit_length=256)

    # Exclusive creation prevents accidental key replacement.
    fd = os.open(
        KEY_FILE,
        os.O_WRONLY | os.O_CREAT | os.O_EXCL,
        0o600
    )

    with os.fdopen(fd, "wb") as file:
        file.write(key)

    print("[+] AES-256 key generated and stored.")
    print("[+] Key permissions: 600")

    return key


def load_key():
    """Load the stored AES-256 key."""

    if not os.path.exists(KEY_FILE):
        raise FileNotFoundError(
            "AES key not found. Generate one first."
        )

    key = open(KEY_FILE, "rb").read()

    if len(key) != 32:
        raise ValueError("Invalid AES-256 key length.")

    return key


def encrypt_message(key, plaintext):
    """Encrypt plaintext using AES-256-GCM."""

    aesgcm = AESGCM(key)

    # Generate a fresh 96-bit nonce.
    nonce = os.urandom(12)

    ciphertext = aesgcm.encrypt(
        nonce,
        plaintext.encode("utf-8"),
        None
    )

    return {
        "nonce": base64.b64encode(nonce).decode(),
        "ciphertext": base64.b64encode(ciphertext).decode()
    }


def decrypt_message(key, encrypted_data):
    """Decrypt and authenticate AES-GCM ciphertext."""

    aesgcm = AESGCM(key)

    nonce = base64.b64decode(
        encrypted_data["nonce"],
        validate=True
    )

    ciphertext = base64.b64decode(
        encrypted_data["ciphertext"],
        validate=True
    )

    if len(nonce) != 12:
        raise ValueError("Invalid AES-GCM nonce length.")

    plaintext = aesgcm.decrypt(
        nonce,
        ciphertext,
        None
    )

    return plaintext.decode("utf-8")


def main():

    parser = argparse.ArgumentParser(
        description="AES-256-GCM Security Demonstration"
    )

    subparsers = parser.add_subparsers(
        dest="command",
        required=True
    )

    subparsers.add_parser("generate-key")

    encrypt_parser = subparsers.add_parser("encrypt")
    encrypt_parser.add_argument("--message", required=True)

    decrypt_parser = subparsers.add_parser("decrypt")
    decrypt_parser.add_argument("--file", required=True)

    args = parser.parse_args()

    try:

        if args.command == "generate-key":
            generate_key()

        elif args.command == "encrypt":

            key = load_key()

            encrypted = encrypt_message(
                key,
                args.message
            )

            output_file = "encrypted_data.json"

            with open(output_file, "w") as file:
                json.dump(encrypted, file, indent=4)

            print("[+] Encryption successful.")
            print("[+] Encrypted data saved:", output_file)

        elif args.command == "decrypt":

            key = load_key()

            with open(args.file, "r") as file:
                encrypted = json.load(file)

            plaintext = decrypt_message(
                key,
                encrypted
            )

            print("[+] Authentication successful.")
            print("[+] Decryption successful.")
            print("[+] Original message:", plaintext)

    except InvalidTag:
        print("[-] Authentication failed. Data may have been modified.")

    except (OSError, ValueError, KeyError, json.JSONDecodeError) as error:
        print("[-] Error:", error)


if __name__ == "__main__":
    main()
