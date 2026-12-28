from datetime import UTC, datetime, timedelta

from jwt import encode
from pwdlib import PasswordHash

from config import settings

_password_hash = PasswordHash.recommended()


def create_access_token(id: str) -> str:
    return encode(
        {
            "sub": str(id),
            "exp": datetime.now(UTC) + timedelta(minutes=30),
        },
        settings.jwt_secret.get_secret_value(),
        algorithm="HS256",
    )


def hash_password(password: str) -> str:
    return _password_hash.hash(password)


def verify_password(password: str, password_hash: str) -> bool:
    return _password_hash.verify(password, password_hash)
