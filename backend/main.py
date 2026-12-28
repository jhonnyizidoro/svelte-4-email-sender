import asyncio
from collections.abc import AsyncGenerator
from contextlib import asynccontextmanager
from typing import Annotated

from fastapi import Depends, FastAPI, HTTPException, Response, status
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.ext.asyncio import AsyncSession

from db import engine, get_session
from schema import Base, User
from schemas import AuthLogin, AuthLoginOut, AuthRegister
from utils import create_access_token, hash_password, verify_password


@asynccontextmanager
async def lifespan(_: FastAPI) -> AsyncGenerator[None]:
    # shortcut: create_all never alters existing tables, use Alembic once the schema changes
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    yield


app = FastAPI(lifespan=lifespan)


@app.post("/auth/login")
async def login(
    payload: AuthLogin, session: Annotated[AsyncSession, Depends(get_session)]
) -> AuthLoginOut:
    user = await session.scalar(select(User).where(User.email == payload.email))

    if user is None:
        raise HTTPException(status.HTTP_401_UNAUTHORIZED, detail="Invalid credentials")

    password_math = await asyncio.to_thread(verify_password, payload.password, user.password_hash)

    if not password_math:
        raise HTTPException(status.HTTP_401_UNAUTHORIZED, detail="Invalid credentials")

    return AuthLoginOut(access_token=create_access_token(str(user.id)))


@app.post("/auth/register", status_code=status.HTTP_201_CREATED)
async def register(
    payload: AuthRegister, session: Annotated[AsyncSession, Depends(get_session)]
) -> Response:
    user = User()
    user.email = payload.email
    user.password_hash = await asyncio.to_thread(hash_password, payload.password)
    session.add(user)

    try:
        await session.commit()
    except IntegrityError as e:
        raise HTTPException(
            status.HTTP_409_CONFLICT, detail="Email or username is already taken"
        ) from e

    return Response(status_code=status.HTTP_201_CREATED)
