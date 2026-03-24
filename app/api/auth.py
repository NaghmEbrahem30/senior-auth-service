from datetime import datetime, timedelta, timezone

import jwt
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field

from app.core.config import settings

router = APIRouter(prefix="/auth", tags=["auth"])


class LoginRequest(BaseModel):
    username: str = Field(min_length=3, max_length=50)
    password: str = Field(min_length=4, max_length=200)


class VerifyRequest(BaseModel):
    token: str


def _create_access_token(username: str) -> str:
    expire_at = datetime.now(timezone.utc) + timedelta(minutes=settings.jwt_expire_minutes)
    payload = {"sub": username, "exp": expire_at}
    return jwt.encode(payload, settings.jwt_secret, algorithm=settings.jwt_algorithm)


@router.post("/login")
def login(data: LoginRequest) -> dict[str, str | int]:
    # Demo-only credential check to keep this sample focused.
    if data.password != "password123":
        raise HTTPException(status_code=401, detail="invalid credentials")

    token = _create_access_token(data.username)
    return {"access_token": token, "token_type": "bearer", "expires_in_minutes": settings.jwt_expire_minutes}


@router.post("/verify")
def verify(data: VerifyRequest) -> dict[str, str]:
    try:
        decoded = jwt.decode(data.token, settings.jwt_secret, algorithms=[settings.jwt_algorithm])
        return {"status": "valid", "subject": decoded.get("sub", "")}
    except jwt.PyJWTError:
        raise HTTPException(status_code=401, detail="invalid token")
