# Cryptography, Key Management & Secure Authentication

**RabTech Academy – Cyber Security & Ethical Hacking Virtual Internship**  
**Task 4 – Cryptography, Key Management & Secure Auth**

## Author

**Tony Chris Binoy**  
GitHub: [@TCBRoot101](https://github.com/TCBRoot101)

## Project Overview

This project demonstrates fundamental cryptographic security practices using Python. It implements authenticated encryption, RSA digital signatures, secure password hashing, and cryptographic key-management practices.

## Technologies Used

- Python 3
- AES-256-GCM
- RSA-2048
- RSA-PSS
- SHA-256
- bcrypt
- Cryptography library

## Project Structure

RabTech_Task4_Cryptography/
│
├── AES-GCM/
│   └── aes_gcm.py
│
├── RSA/
│   ├── keys/                 # Generated locally; excluded from Git
│   └── rsa_signature.py
│
├── Password-Hashing/
│   └── bcrypt_auth.py
│
├── Key-Management/
│   └── key_management.md
│
├── Documentation/
│   └── SECURITY.md
│
├── Evidence/
│   └── TEST_RESULTS.md
│
├── tests/
│   └── test_crypto.py
│
├── requirements.txt
├── README.md
└── .gitignore

Cryptographic keys are generated locally and intentionally excluded from version control.

## Implemented Features

### 1. AES-256-GCM Encryption

- AES-256 authenticated encryption.
- Random 12-byte nonce generation.
- Secure 256-bit key generation.
- Authentication and integrity verification.
- Tampered ciphertext rejection.

### 2. RSA-2048 Digital Signatures

- RSA-2048 public/private key generation.
- Encrypted private-key storage.
- RSA-PSS digital signatures.
- SHA-256 hashing.
- Signature verification.
- Modified-message rejection.

### 3. bcrypt Password Hashing

- Secure one-way password hashing.
- Automatic salt generation.
- Configurable work factor (12).
- Password verification.
- Incorrect-password rejection.
- Input validation for bcrypt's 72-byte limit.

### 4. Key Management

Documentation covers:

- Secure key generation.
- Key storage and permissions.
- Private-key protection.
- Key rotation.
- Secret management.
- Secure cryptographic practices.

## Installation

Clone the repository:

```bash
git clone https://github.com/TCBRoot101/RabTech-Task4-Cryptography.git
cd RabTech-Task4-Cryptography
```

Create a virtual environment:

```bash
python -m venv .venv
source .venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Usage

### AES-256-GCM

Generate an AES key:

```bash
python AES-GCM/aes_gcm.py generate-key
```

Encrypt a message:

```bash
python AES-GCM/aes_gcm.py encrypt --message "Secure Encryption Test"
```

Decrypt encrypted data:

```bash
python AES-GCM/aes_gcm.py decrypt --file encrypted_data.json
```

### RSA Digital Signatures

Run:

```bash
python RSA/rsa_signature.py
```

The program generates an RSA key pair, encrypts the private key with a user-supplied passphrase, reloads the keys from storage, signs a test message, and verifies its signature.

### bcrypt Password Hashing

Run:

```bash
python Password-Hashing/bcrypt_auth.py
```

Enter a test password when prompted to demonstrate hashing and password verification.

## Security Testing Results

| Test | Result |
|---|---|
| AES-256-GCM encryption | Passed |
| AES-256-GCM decryption | Passed |
| AES-GCM tamper detection | Passed |
| RSA-2048 key generation | Passed |
| Encrypted private-key loading | Passed |
| RSA-PSS signature verification | Passed |
| Modified-message rejection | Passed |
| bcrypt password hashing | Passed |
| Correct password verification | Passed |
| Incorrect password rejection | Passed |
| Git secret exclusions | Passed |

## Security Considerations

- Private keys and AES secret keys must never be committed to Git.
- Private-key passphrases must remain confidential.
- AES-GCM nonces must never be reused with the same key.
- Passwords should be stored as secure password hashes rather than plaintext.
- Production systems should use appropriate secret-management solutions and documented key-rotation procedures.

**Note:** This project is an educational demonstration and is not a complete production authentication or key-management system.

## License

This project is intended for educational and cybersecurity learning purposes.
