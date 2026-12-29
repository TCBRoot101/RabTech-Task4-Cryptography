# Cryptographic Security Test Results

Project: RabTech Academy Internship - Task 4
Author: Tony Chris Binoy
Date: 29 December 2026

## Automated Testing

Command:
python -m unittest discover -s tests -v

Total tests: 6
Passed: 6
Failed: 0

## Test Results

### AES-256-GCM
- Encryption and decryption: PASS
- Tampered ciphertext rejection: PASS

### RSA-2048 Digital Signatures
- Valid signature verification: PASS
- Modified-message rejection: PASS

### bcrypt Password Hashing
- Correct password verification: PASS
- Incorrect password rejection: PASS

## Conclusion

All six automated tests completed successfully.
The implementations demonstrated encryption/decryption,
signature verification, password verification, and
rejection of modified cryptographic data.
