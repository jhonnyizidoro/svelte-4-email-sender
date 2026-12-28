import asyncio
from collections.abc import AsyncGenerator, Sequence
from contextlib import asynccontextmanager
from email.message import EmailMessage
from typing import Annotated

from fastapi import Depends, FastAPI, HTTPException, Response, status
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.ext.asyncio import AsyncSession

from db import engine, get_session
from models import Base, Email, EmailStatus, User
from schemas import AuthLogin, AuthLoginOut, AuthRegister, EmailOut, SendEmail
from tasks import EVENTS
from tasks import app as celery_app
from utils import (
    create_access_token,
    get_current_user,
    hash_password,
    html_to_text,
    verify_password,
)


@asynccontextmanager
async def lifespan(_: FastAPI) -> AsyncGenerator[None]:
    # shortcut: create_all never alters existing tables, use Alembic once the schema changes
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    yield


app = FastAPI(lifespan=lifespan)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,  # Must be False when allow_origins=["*"]
    allow_methods=["*"],
    allow_headers=["*"],
)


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


@app.post("/email/send", response_model=EmailOut)
async def send_email(
    payload: SendEmail,
    user: Annotated[User, Depends(get_current_user)],
    session: Annotated[AsyncSession, Depends(get_session)],
) -> Email:
    message = EmailMessage()
    message["From"] = user.email
    message["To"] = payload.to
    message["Subject"] = payload.subject
    message.set_content(payload.body, subtype="html")

    email = Email()
    email.user_id = user.id
    email.preview = html_to_text(payload.body)
    email.to = payload.to
    email.subject = payload.subject
    session.add(email)
    # Commit before queueing: the worker updates this row
    await session.commit()

    try:
        # Celery sends task args as JSON, so the id and the message travel as strings
        await asyncio.to_thread(
            celery_app.send_task,
            EVENTS["SEND_EMAIL"],
            args=[str(email.id), message.as_string()],
        )
    except Exception:
        email.status = EmailStatus.FAILED
        await session.commit()
        raise

    return email


@app.get("/email/get", response_model=list[EmailOut])
async def get_user_emails(
    user: Annotated[User, Depends(get_current_user)],
    session: Annotated[AsyncSession, Depends(get_session)],
) -> Sequence[Email]:
    # shortcut: returns every email, add pagination when histories get long
    emails = await session.scalars(
        select(Email).where(Email.user_id == user.id).order_by(Email.created_at.desc())
    )

    return emails.all()
