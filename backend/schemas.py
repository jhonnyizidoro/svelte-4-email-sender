from typing import Annotated

from pydantic import AfterValidator, BaseModel, EmailStr, Field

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
    subject: str = Field(min_length=3, max_length=50, pattern=r"^[^\p{Cc}\p{Zl}\p{Zp}]*$")
