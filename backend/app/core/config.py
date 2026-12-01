import os
from pydantic_settings import BaseSettings

# Use /tmp on Vercel / serverless or whenever the working directory is read-only
_is_serverless = bool(
    os.getenv("VERCEL")
    or os.getenv("VERCEL_ENV")
    or os.getenv("AWS_LAMBDA_FUNCTION_NAME")
    or not os.access(".", os.W_OK)
)
default_db = "sqlite:////tmp/cloudsentinel.db" if _is_serverless else "sqlite:///./cloudsentinel.db"

class Settings(BaseSettings):
    PROJECT_NAME: str = "CloudSentinel"
    API_V1_STR: str = "/api"
    SECRET_KEY: str = os.getenv("SECRET_KEY", "cloudsentinel-super-secret-security-jwt-key-2026-prod")
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60 * 24  # 24 hours
    DATABASE_URL: str = os.getenv("DATABASE_URL", default_db)
    
    # CORS
    BACKEND_CORS_ORIGINS: list[str] = [
        "http://localhost:5173",
        "http://127.0.0.1:5173",
        "http://localhost:3000",
        "http://localhost:8000"
    ]

    class Config:
        case_sensitive = True

settings = Settings()
