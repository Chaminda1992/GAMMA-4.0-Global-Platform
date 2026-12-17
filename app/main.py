from pathlib import Path

from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles

from app.config import settings
from app.database import Base, engine
from app.routers import auth, plans, billing, admin

# Database schema creation is opt-in. Connecting to PostgreSQL while importing
# the ASGI app can crash serverless cold starts before any route is available.
if settings.auto_create_db:
    Base.metadata.create_all(bind=engine)

app = FastAPI(title=settings.app_name, version="0.1.1")
app.include_router(auth.router)
app.include_router(plans.router)
app.include_router(billing.router)
app.include_router(admin.router)


@app.get("/health")
def health():
    return {"status": "ok", "environment": settings.app_env}


# Serve the responsive web experience at / while keeping API docs at /docs.
static_dir = Path(__file__).parent / "static"
app.mount("/", StaticFiles(directory=static_dir, html=True), name="frontend")
