from fastapi import APIRouter

router = APIRouter(tags=["Plans"])

@router.get("/plans")
def plans():
    return [
        {"id": "free", "name": "Free", "price": 0, "currency": "USD", "interval": None},
        {"id": "premium_monthly", "name": "Premium", "price": None,
         "currency": "USD", "interval": "month", "note": "Price configured in Stripe"},
    ]
