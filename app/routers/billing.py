import stripe
from fastapi import APIRouter, Depends, HTTPException, Request
from sqlalchemy.orm import Session
from app.config import settings
from app.database import get_db
from app.models import User
from app.deps import current_user

router = APIRouter(prefix="/billing", tags=["Billing"])

@router.post("/checkout")
def checkout(user: User = Depends(current_user)):
    if not settings.stripe_secret_key or not settings.stripe_price_premium_monthly:
        raise HTTPException(status_code=503, detail="Billing is not configured")
    stripe.api_key = settings.stripe_secret_key
    session = stripe.checkout.Session.create(
        mode="subscription",
        line_items=[{"price": settings.stripe_price_premium_monthly, "quantity": 1}],
        customer_email=user.email,
        client_reference_id=str(user.id),
        success_url=settings.frontend_success_url,
        cancel_url=settings.frontend_cancel_url,
        metadata={"user_id": str(user.id)},
    )
    return {"checkout_url": session.url}

@router.post("/webhook")
async def webhook(request: Request, db: Session = Depends(get_db)):
    if not settings.stripe_webhook_secret:
        raise HTTPException(status_code=503, detail="Webhook is not configured")
    payload = await request.body()
    signature = request.headers.get("stripe-signature", "")
    try:
        event = stripe.Webhook.construct_event(payload, signature, settings.stripe_webhook_secret)
    except Exception:
        raise HTTPException(status_code=400, detail="Invalid webhook signature or payload")

    # TODO production: persist event IDs in a billing_events table with a UNIQUE constraint
    # and process idempotently; handle subscription updates, cancellations and refunds.
    if event["type"] == "checkout.session.completed":
        session = event["data"]["object"]
        user_id = session.get("client_reference_id") or session.get("metadata", {}).get("user_id")
        if user_id:
            user = db.get(User, int(user_id))
            if user:
                user.is_premium = True
                db.commit()
    return {"received": True}
