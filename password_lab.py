import hashlib
import hmac
import secrets

def hash_password(password: str, salt: bytes) -> bytes:
    return hashlib.scrypt(
        password.encode("utf-8"),
        salt=salt,
        n=16384,
        r=8,
        p=1,
    )

def create_record(password: str) -> tuple[bytes, bytes]:
    salt = secrets.token_bytes(16)
    return salt, hash_password(password, salt)

def verify_password(attempt: str, salt: bytes, stored_hash: bytes) -> bool:
    attempt_hash = hash_password(attempt, salt)
    return hmac.compare_digest(attempt_hash, stored_hash)

pw = input("Create a password to store: ")
salt_1, hash_1 = create_record(pw)
salt_2, hash_2 = create_record(pw)  # same password, different salt!

print("\nStored record 1 hash:", hash_1.hex()[:32], "...")
print("Stored record 2 hash:", hash_2.hex()[:32], "...")
print("Are the two hashes identical?", hash_1 == hash_2)

check = input("\nLog in by re-typing your password: ")
print("LOGIN SUCCESS!" if verify_password(check, salt_1, hash_1) else "Access denied.")
