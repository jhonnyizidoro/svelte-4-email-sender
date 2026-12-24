from datetime import UTC, datetime, timedelta

from jwt import encode

from config import settings


def create_access_token(id: str) -> str:
    return encode(
        {
            "sub": str(id),
            "exp": datetime.now(UTC) + timedelta(minutes=30),
        },
        settings.jwt_secret.get_secret_value(),
        algorithm="HS256",
    )
