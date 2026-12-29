import os
import getpass

from cryptography.hazmat.primitives.asymmetric import rsa, padding
from cryptography.hazmat.primitives import hashes, serialization
from cryptography.exceptions import InvalidSignature


KEY_DIR = "/home/BAZIGAR/RabTech_Task4_Cryptography/RSA/keys"


def generate_rsa_keys():
    """Generate RSA-2048 keys and reload them from encrypted storage."""

    os.makedirs(KEY_DIR, mode=0o700, exist_ok=True)
    os.chmod(KEY_DIR, 0o700)

    passphrase = getpass.getpass("Enter private-key encryption passphrase: ")
    confirmation = getpass.getpass("Confirm passphrase: ")

    if len(passphrase) < 12:
        raise ValueError("Passphrase must contain at least 12 characters.")

    if passphrase != confirmation:
        raise ValueError("Passphrases do not match.")

    private_key = rsa.generate_private_key(
        public_exponent=65537,
        key_size=2048
    )

    public_key = private_key.public_key()

    private_pem = private_key.private_bytes(
        encoding=serialization.Encoding.PEM,
        format=serialization.PrivateFormat.PKCS8,
        encryption_algorithm=serialization.BestAvailableEncryption(
            passphrase.encode("utf-8")
        )
    )

    public_pem = public_key.public_bytes(
        encoding=serialization.Encoding.PEM,
        format=serialization.PublicFormat.SubjectPublicKeyInfo
    )

    private_path = os.path.join(KEY_DIR, "private_key.pem")
    public_path = os.path.join(KEY_DIR, "public_key.pem")

    # Save both matching keys before attempting to reload either.
    with open(private_path, "wb") as file:
        file.write(private_pem)

    os.chmod(private_path, 0o600)

    with open(public_path, "wb") as file:
        file.write(public_pem)

    os.chmod(public_path, 0o644)

    # Reload the encrypted private key from disk.
    with open(private_path, "rb") as file:
        encrypted_private_pem = file.read()

    loaded_private_key = serialization.load_pem_private_key(
        encrypted_private_pem,
        password=passphrase.encode("utf-8")
    )

    # Reload the matching public key from disk.
    with open(public_path, "rb") as file:
        saved_public_pem = file.read()

    loaded_public_key = serialization.load_pem_public_key(saved_public_pem)

    print("\\n[+] RSA-2048 key pair generated.")
    print("[+] Private key encrypted and saved.")
    print("[+] Private-key permissions: 600")
    print("[+] Public key saved.")
    print("[+] Encrypted private key loaded successfully.")
    print("[+] Public key loaded successfully.")

    return loaded_private_key, loaded_public_key


def sign_message(private_key, message):
    """Sign a message using RSA-PSS and SHA-256."""

    return private_key.sign(
        message.encode("utf-8"),
        padding.PSS(
            mgf=padding.MGF1(hashes.SHA256()),
            salt_length=padding.PSS.MAX_LENGTH
        ),
        hashes.SHA256()
    )


def verify_signature(public_key, message, signature):
    """Verify an RSA-PSS digital signature."""

    try:
        public_key.verify(
            signature,
            message.encode("utf-8"),
            padding.PSS(
                mgf=padding.MGF1(hashes.SHA256()),
                salt_length=padding.PSS.MAX_LENGTH
            ),
            hashes.SHA256()
        )
        return True

    except InvalidSignature:
        return False


def main():
    print("\n[+] RSA-2048 Digital Signature Demonstration")

    private_key, public_key = generate_rsa_keys()

    message = "RabTech Academy Task 4 - Digital Signature Test"

    signature = sign_message(private_key, message)

    print("\n[+] Message signed successfully.")
    print("[+] Signature size:", len(signature), "bytes")

    if verify_signature(public_key, message, signature):
        print("[+] Signature verification successful.")

    modified_message = message + " MODIFIED"

    if not verify_signature(public_key, modified_message, signature):
        print("[+] Tampered message rejected successfully.")
    else:
        print("[-] ERROR: Tampered message accepted!")


if __name__ == "__main__":
    try:
        main()
    except (ValueError, OSError) as error:
        print("[-] Error:", error)
