from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_health_reports_status():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"


def test_plans_include_free_and_premium():
    response = client.get("/plans")
    assert response.status_code == 200
    plans = response.json()
    assert {plan["id"] for plan in plans} == {"free", "premium_monthly"}
    free = next(plan for plan in plans if plan["id"] == "free")
    assert free["price"] == 0
    assert free["currency"] == "USD"


def test_billing_checkout_requires_authentication():
    response = client.post("/billing/checkout")
    assert response.status_code in (401, 403)


def test_me_requires_authentication():
    response = client.get("/auth/me")
    assert response.status_code in (401, 403)
