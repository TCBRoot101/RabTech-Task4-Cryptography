# Security Documentation

## Project
RabTech Academy – Cyber Security & Ethical Hacking Internship  
Task 4: Cryptography, Key Management & Secure Authentication

## 1. Cryptographic Algorithms

| Component | Algorithm | Purpose |
|---|---|---|
| Symmetric encryption | AES-256-GCM | Confidentiality and integrity |
| Asymmetric cryptography | RSA-2048 | Public/private key operations |
| Digital signatures | RSA-PSS with SHA-256 | Authenticity and integrity |
| Password hashing | bcrypt | Secure password storage |

## 2. AES-256-GCM

The AES implementation uses a randomly generated 256-bit key and a fresh 96-bit nonce for each encryption operation.

GCM provides authenticated encryption. During decryption, the authentication tag is verified automatically. Modified ciphertext or an invalid authentication tag causes decryption to fail.

**Security requirement:** A nonce must never be reused with the same AES-GCM key.

## 3. RSA Digital Signatures

The RSA implementation generates a 2048-bit key pair.

- The private key signs messages.
- The public key verifies signatures.
- RSA-PSS padding and SHA-256 are used.
- Modified messages must fail signature verification.

Private keys must remain confidential. Public keys may be distributed through authenticated channels.

## 4. bcrypt Password Hashing

The password demonstration uses bcrypt with a work factor of 12.

- A unique random salt is generated automatically.
- Passwords are stored as one-way hashes.
- bcrypt.checkpw() verifies passwords.
- Incorrect passwords must be rejected.

The work factor should be benchmarked and adjusted according to application performance and security requirements.

## 5. Secret Protection

The project follows these security principles:

- Never commit private keys or passwords to GitHub.
- Never hardcode production encryption keys.
- Use secure secret managers for production systems.
- Restrict access to private-key files.
- Use encrypted backups.
- Rotate compromised or outdated keys.
- Keep cryptographic dependencies updated.

## 6. Security Testing

The project includes the following verification scenarios:

| Test | Expected result |
|---|---|
| AES encryption/decryption | Original message recovered |
| AES ciphertext modification | Authentication failure |
| RSA signature verification | Valid signature accepted |
| RSA modified-message test | Invalid signature rejected |
| bcrypt correct password | Authentication successful |
| bcrypt incorrect password | Authentication rejected |

## 7. Limitations

This project is an educational demonstration, not a production-ready authentication or key-management system.

Production deployments require additional controls, including secure key provisioning, protected secret storage, access control, monitoring, backup management and formal security testing.

## 8. Conclusion

This project demonstrates fundamental cryptographic security practices using Python. It covers authenticated encryption, public-key digital signatures, password hashing and secure key-management principles.
