from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.config import settings
from app.database import get_db
from app.deps import current_user
from app.models import User

router = APIRouter(prefix="/admin", tags=["Admin Control Panel"])

def require_admin(user: User = Depends(current_user)) -> User:
    configured_email = settings.admin_email.strip().lower()
    if not configured_email or user.email.lower() != configured_email:
        raise HTTPException(status_code=403, detail="Administrator access is not enabled for this account")
    if not user.is_verified:
        raise HTTPException(status_code=403, detail="Admin account must have a verified email")
    return user

@router.get("/overview")
def overview(admin: User = Depends(require_admin), db: Session = Depends(get_db)):
    total = db.query(User).count()
    verified = db.query(User).filter(User.is_verified.is_(True)).count()
    premium = db.query(User).filter(User.is_premium.is_(True)).count()
    return {"platform": settings.app_name, "environment": settings.app_env,
            "status": "ok", "total_users": total, "verified_users": verified,
            "premium_users": premium, "admin_email": admin.email}

@router.get("/users")
def users(admin: User = Depends(require_admin), db: Session = Depends(get_db)):
    rows = db.query(User).order_by(User.created_at.desc()).limit(200).all()
    return [{"id": u.id, "email": u.email, "verified": u.is_verified,
             "premium": u.is_premium, "created_at": u.created_at.isoformat() if u.created_at else None}
            for u in rows]

@router.patch("/users/{user_id}/premium")
def set_premium(user_id: int, enabled: bool, admin: User = Depends(require_admin),
                db: Session = Depends(get_db)):
    target = db.get(User, user_id)
    if not target:
        raise HTTPException(status_code=404, detail="User not found")
    target.is_premium = enabled
    db.commit()
    return {"id": target.id, "email": target.email, "premium": target.is_premium}
