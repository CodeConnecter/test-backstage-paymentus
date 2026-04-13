from pydantic_settings import BaseSettings
from typing import List, Optional


class Settings(BaseSettings):
    # ── Service identity ────────────────────────────────────────────────────
    SERVICE_NAME: str = "paymentus-service"
    VERSION: str = "1.0.0"
    ENV: str = "development"
    DEBUG: bool = False
    PORT: int = 8000
    LOG_LEVEL: str = "INFO"

    # ── API ─────────────────────────────────────────────────────────────────
    API_PREFIX: str = "/api/v1"
    ALLOWED_ORIGINS: List[str] = ["*"]

    # ── Database ───────────────────────────────────────────────────────────
    DATABASE_URL: Optional[str] = "postgresql+asyncpg://user:password@localhost:5432/paymentus-service"
    MONGODB_URL: Optional[str] = None
    MONGODB_DB: Optional[str] = "paymentus-service"

    # ── Auth ────────────────────────────────────────────────────────────────
    SECRET_KEY: str = "change-me-in-production"
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30

    class Config:
        env_file = ".env"
        case_sensitive = True


settings = Settings()
