from pwdlib import PasswordHash

password_hash = PasswordHash.recommended()  # argon2
hashed = password_hash.hash("mypassword")
password_hash.verify("mypassword", hashed)


def hash_password(password: str) -> str:
    """return the hsahed password"""
    return password_hash.hash(password)


def verify_password(plain_password: str, hashed_password: str) -> bool:
    """compare the entered password with hashed password"""
    return password_hash.verify(plain_password, hashed_password)
