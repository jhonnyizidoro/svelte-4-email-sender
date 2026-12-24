from fastapi import FastAPI, HTTPException, status

from schemas import AuthLogin, AuthLoginOut
from utils import create_access_token

app = FastAPI()

# TODO: hardcoded test until we have registration
fake_user = {
    "id": "6dfc8db3-4efc-40f5-8649-abada761df97",
    "email": "admin@admin.com",
    "password": "adminadmin",
}


@app.post("/auth/login")
async def login(payload: AuthLogin) -> AuthLoginOut:
    is_valid = payload.email == fake_user["email"] and payload.password == fake_user["password"]

    if not is_valid:
        raise HTTPException(status.HTTP_401_UNAUTHORIZED, detail="Invalid credentials")

    return AuthLoginOut(access_token=create_access_token(fake_user["id"]))
