from typing import Annotated

from pydantic import AfterValidator, BaseModel, EmailStr, Field


class AuthRegister(BaseModel):
    email: Annotated[EmailStr, AfterValidator(str.lower)]
    password: str = Field(min_length=3, max_length=50)


class AuthLogin(BaseModel):
    email: Annotated[EmailStr, AfterValidator(str.lower)]
    password: str = Field(min_length=3, max_length=50)


class AuthLoginOut(BaseModel):
    access_token: str
