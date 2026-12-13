from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app.models import User
from app.schemas import (RegisterRequest, LoginRequest, UserResponse, TokenResponse,
                         VerifyEmailRequest, PasswordResetRequest, PasswordResetConfirmRequest)
from app.security import hash_password, verify_password, create_token, decode_token
from app.deps import current_user
from app.email_service import send_verification_email, send_password_reset_email

router = APIRouter(prefix="/auth", tags=["Authentication"])

@router.post("/register", response_model=UserResponse, status_code=201)
def register(data: RegisterRequest, db: Session = Depends(get_db)):
    email = data.email.lower().strip()
    if db.query(User).filter(User.email == email).first():
        raise HTTPException(status_code=409, detail="Email already registered")
    user = User(email=email, password_hash=hash_password(data.password))
    db.add(user)
    db.commit()
    db.refresh(user)
    token = create_token(str(user.id), purpose="verify_email", minutes=60 * 24)
    send_verification_email(user.email, token)
    return user

@router.post("/login", response_model=TokenResponse)
def login(data: LoginRequest, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.email == data.email.lower().strip()).first()
    if not user or not verify_password(data.password, user.password_hash):
        raise HTTPException(status_code=401, detail="Invalid email or password")
    if not user.is_verified:
        raise HTTPException(status_code=403, detail="Please verify your email first")
    return {"access_token": create_token(str(user.id))}

@router.get("/me", response_model=UserResponse)
def me(user: User = Depends(current_user)):
    return user

@router.post("/verify-email")
def verify_email(data: VerifyEmailRequest, db: Session = Depends(get_db)):
    try:
        payload = decode_token(data.token, purpose="verify_email")
        user = db.get(User, int(payload["sub"]))
    except Exception:
        user = None
    if not user:
        raise HTTPException(status_code=400, detail="Invalid or expired verification token")
    user.is_verified = True
    db.commit()
    return {"message": "Email verified"}

@router.post("/password-reset/request")
def request_reset(data: PasswordResetRequest, db: Session = Depends(get_db)):
    # Same response for known/unknown emails to reduce account enumeration.
    user = db.query(User).filter(User.email == data.email.lower().strip()).first()
    if user:
        token = create_token(str(user.id), purpose="password_reset", minutes=20)
        send_password_reset_email(user.email, token)
    return {"message": "If the account exists, a reset email will be sent"}

@router.post("/password-reset/confirm")
def confirm_reset(data: PasswordResetConfirmRequest, db: Session = Depends(get_db)):
    try:
        payload = decode_token(data.token, purpose="password_reset")
        user = db.get(User, int(payload["sub"]))
    except Exception:
        user = None
    if not user:
        raise HTTPException(status_code=400, detail="Invalid or expired reset token")
    user.password_hash = hash_password(data.new_password)
    db.commit()
    return {"message": "Password updated"}
