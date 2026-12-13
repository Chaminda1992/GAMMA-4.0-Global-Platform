from fastapi import FastAPI
from app.config import settings
from app.database import Base, engine
from app.routers import auth, plans, billing

# Starter convenience only. Use Alembic migrations in deployed environments.
Base.metadata.create_all(bind=engine)

app = FastAPI(title=settings.app_name, version="0.1.0")
app.include_router(auth.router)
app.include_router(plans.router)
app.include_router(billing.router)

@app.get("/health")
def health():
    return {"status": "ok", "environment": settings.app_env}
