from datetime import UTC, datetime, timedelta
from html import unescape
from typing import Annotated
from uuid import UUID

import nh3
from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from jwt import InvalidTokenError, decode, encode
from pwdlib import PasswordHash
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from config import settings
from db import get_session
from models import User

_password_hash = PasswordHash.recommended()
_oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/auth/login")


def create_access_token(id: str) -> str:
    return encode(
        {
            "sub": str(id),
            "exp": datetime.now(UTC) + timedelta(minutes=30),
        },
        settings.jwt_secret.get_secret_value(),
        algorithm="HS256",
    )


def decode_access_token(token: str) -> UUID:
    try:
        claims = decode(token, settings.jwt_secret.get_secret_value(), algorithms=["HS256"])
    except InvalidTokenError as e:
        raise HTTPException(status.HTTP_401_UNAUTHORIZED, detail="Invalid or expired token") from e
    return UUID(claims["sub"])


def hash_password(password: str) -> str:
    return _password_hash.hash(password)


def verify_password(password: str, password_hash: str) -> bool:
    return _password_hash.verify(password, password_hash)


def sanitize_html(html: str) -> str:
    return nh3.clean(html)


def html_to_text(html: str, max_length: int = 320) -> str:
    # nh3 returns HTML, so "&" comes back as "&amp;"
    text = unescape(nh3.clean(html, tags=set()))

    if len(text) <= max_length:
        return text

    return f"{text[: max_length - 3]}..."


async def get_current_user(
    token: Annotated[str, Depends(_oauth2_scheme)],
    session: Annotated[AsyncSession, Depends(get_session)],
) -> User:
    user_id = decode_access_token(token)

    user = await session.scalar(select(User).where(User.id == user_id))

    if user is None:
        raise HTTPException(status.HTTP_401_UNAUTHORIZED, detail="Invalid or expired token")

    return user
