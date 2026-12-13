from datetime import datetime, timedelta, timezone
from argon2 import PasswordHasher
from jose import jwt
from app.config import settings

_hasher = PasswordHasher()
ALGORITHM = "HS256"

def hash_password(password: str) -> str:
    return _hasher.hash(password)

def verify_password(password: str, password_hash: str) -> bool:
    try:
        return _hasher.verify(password_hash, password)
    except Exception:
        return False

def create_token(subject: str, purpose: str = "access", minutes: int | None = None) -> str:
    expires = datetime.now(timezone.utc) + timedelta(minutes=minutes or settings.jwt_expire_minutes)
    return jwt.encode({"sub": subject, "purpose": purpose, "exp": expires}, settings.jwt_secret, algorithm=ALGORITHM)

def decode_token(token: str, purpose: str = "access") -> dict:
    payload = jwt.decode(token, settings.jwt_secret, algorithms=[ALGORITHM])
    if payload.get("purpose") != purpose:
        raise ValueError("Invalid token purpose")
    return payload
