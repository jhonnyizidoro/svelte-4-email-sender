from datetime import UTC, datetime
from typing import Annotated
from uuid import UUID

from pydantic import AfterValidator, BaseModel, EmailStr, Field

from models import EmailStatus
from utils import sanitize_html


class AuthRegister(BaseModel):
    email: Annotated[EmailStr, AfterValidator(str.lower)]
    password: str = Field(min_length=3, max_length=50)


class AuthLogin(BaseModel):
    email: Annotated[EmailStr, AfterValidator(str.lower)]
    password: str = Field(min_length=3, max_length=50)


class AuthLoginOut(BaseModel):
    access_token: str


class SendEmail(BaseModel):
    to: Annotated[EmailStr, AfterValidator(str.lower)]
    body: Annotated[str, AfterValidator(sanitize_html)]
    # Email headers must be one line: no control characters or Unicode line breaks
    subject: str = Field(min_length=3, max_length=150, pattern=r"^[^\p{Cc}\p{Zl}\p{Zp}]*$")


class EmailOut(BaseModel):
    id: UUID
    to: str
    subject: str
    preview: str
    status: EmailStatus
    # SQLite drops the timezone, and without it browsers read the date as local time
    created_at: Annotated[datetime, AfterValidator(lambda d: d.replace(tzinfo=UTC))]
