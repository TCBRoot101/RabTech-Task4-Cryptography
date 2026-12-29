import bcrypt
import getpass


# Configurable bcrypt work factor.
WORK_FACTOR = 12

# bcrypt supports a maximum input length of 72 bytes.
MAX_PASSWORD_BYTES = 72


def validate_password(password):
    """Validate password input before hashing."""

    password_bytes = password.encode("utf-8")

    if not password:
        raise ValueError("Password cannot be empty.")

    if len(password_bytes) > MAX_PASSWORD_BYTES:
        raise ValueError("Password exceeds bcrypt's 72-byte limit.")

    return password_bytes


def hash_password(password):
    """Generate a salted bcrypt password hash."""

    password_bytes = validate_password(password)

    salt = bcrypt.gensalt(rounds=WORK_FACTOR)

    return bcrypt.hashpw(password_bytes, salt)


def verify_password(password, stored_hash):
    """Verify a password against its stored bcrypt hash."""

    password_bytes = validate_password(password)

    return bcrypt.checkpw(password_bytes, stored_hash)


def main():
    print("\n[+] bcrypt Password Security Demonstration")

    try:
        password = getpass.getpass("[?] Enter a test password: ")

        password_hash = hash_password(password)

        print("\n[+] Password hashed successfully.")
        print("[+] Algorithm: bcrypt")
        print("[+] Work factor:", WORK_FACTOR)
        print("[+] Automatic salt generation: Enabled")
        print("[+] Password stored as a one-way hash.")

        if verify_password(password, password_hash):
            print("\n[+] Correct password verification: SUCCESS")
        else:
            print("\n[-] Correct password verification: FAILED")

        incorrect_password = password + "_wrong"

        if not verify_password(incorrect_password, password_hash):
            print("[+] Incorrect password rejection: SUCCESS")
        else:
            print("[-] ERROR: Incorrect password accepted!")

    except ValueError as error:
        print("[-] Error:", error)


if __name__ == "__main__":
    main()

