# Cryptographic Key Management and Security Best Practices

## 1. Introduction

Cryptographic key management involves securely generating, storing, accessing, distributing, rotating and destroying cryptographic keys.

Poor key management can compromise otherwise secure encryption systems. Therefore, cryptographic keys and sensitive secrets must be protected throughout their lifecycle.

## 2. Secure Key Generation

- Generate cryptographic keys using trusted cryptographic libraries.
- Use cryptographically secure random number generators.
- Use AES-256 keys for authenticated symmetric encryption.
- Use RSA keys of at least 2048 bits where RSA is required.
- Never generate cryptographic keys using predictable random values.

## 3. Secure Key Storage

- Never hardcode encryption keys or passwords in source code.
- Never upload private keys, API keys or secrets to public repositories.
- Use dedicated secret-management systems or hardware security modules in production.
- Encrypt sensitive private-key files using a strong passphrase.
- Restrict private-key file permissions to the authorized owner.
- Store public and private keys separately.
- Maintain secure, encrypted backups of critical keys.

## 4. Access Control

- Follow the principle of least privilege.
- Allow only authorized users and applications to access cryptographic keys.
- Use role-based access control where appropriate.
- Monitor and audit access to sensitive key material.
- Avoid sharing private keys between unrelated applications or environments.

## 5. Key Rotation

Key rotation means replacing an existing cryptographic key with a new key periodically or when a security concern arises.

Recommended practices:

1. Generate a new cryptographic key securely.
2. Assign a unique key identifier or version.
3. Update applications to use the new key.
4. Re-encrypt stored data when required.
5. Retain old keys securely for authorized decryption of existing data, where necessary.
6. Revoke or securely destroy old keys when they are no longer needed.

If a key is suspected of compromise, initiate emergency rotation and investigate possible unauthorized access.

## 6. AES-GCM Security

- Use AES-256-GCM for authenticated encryption.
- Generate a unique 96-bit nonce for every encryption under a given key.
- Never reuse a nonce with the same AES-GCM key.
- Store the nonce alongside the ciphertext.
- Use additional authenticated data (AAD) when appropriate.
- Reject ciphertext when authentication verification fails.
- Protect AES keys against unauthorized access.

## 7. RSA Private-Key Protection

- Use RSA keys of at least 2048 bits.
- Prefer RSA-PSS with SHA-256 for digital signatures.
- Encrypt private keys when stored in PEM format.
- Protect private-key passphrases.
- Never distribute private keys.
- Share public keys through authenticated channels.

## 8. Password Security

- Store passwords using dedicated password-hashing algorithms such as bcrypt.
- Use a unique salt for each password.
- Select and periodically review an appropriate bcrypt work factor.
- Never store plaintext passwords.
- Never log passwords or authentication secrets.
- Use secure password verification functions.
- Apply rate limiting to authentication endpoints.

## 9. Secure Development Practices

- Keep cryptographic libraries updated.
- Exclude secret files and private keys from Git repositories.
- Use environment-specific secrets for development, testing and production.
- Avoid exposing sensitive cryptographic information in logs.
- Perform security testing after cryptographic implementation changes.

## 10. Conclusion

Secure cryptographic implementation requires more than selecting strong algorithms. Proper key generation, secure storage, access control, rotation, monitoring and disposal are essential to protecting sensitive information.
