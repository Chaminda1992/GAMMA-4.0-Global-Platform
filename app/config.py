from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_name: str = "GAMMA 4.0"
    app_env: str = "development"
    database_url: str = "sqlite:///./gamma.db"
    jwt_secret: str = "development-only-change-this-secret"
    jwt_expire_minutes: int = 30
    auto_create_db: bool = False
    admin_email: str = ""
    stripe_secret_key: str = ""
    stripe_webhook_secret: str = ""
    stripe_price_premium_monthly: str = ""
    frontend_success_url: str = "https://example.com/billing/success"
    frontend_cancel_url: str = "https://example.com/billing/cancel"
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")


settings = Settings()
