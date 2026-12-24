from typing import Annotated

from pydantic import AfterValidator, BaseModel, EmailStr, Field


class AuthLogin(BaseModel):
    email: Annotated[EmailStr, AfterValidator(str.lower)]
    password: str = Field(min_length=6, max_length=50)


class AuthLoginOut(BaseModel):
    access_token: str
