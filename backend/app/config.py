"""Application configuration using Pydantic settings."""
from typing import List

from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    """Application configuration."""

    # App Settings
    APP_NAME: str = "LearnOS AI Backend"
    APP_VERSION: str = "0.1.0"
    DEBUG: bool = False
    ENVIRONMENT: str = "production"

    # Database
    DATABASE_URL: str = "postgresql://postgres:postgres@localhost:5432/learnos_ai"

    # Redis (Optional - only needed for Celery tasks)
    REDIS_URL: str = "redis://localhost:6379/0"
    USE_CELERY: bool = False  # Set to True if Redis is available

    # JWT
    SECRET_KEY: str = "change-this-secret-key-in-production"
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30

    # LLM Configuration
    LLM_PROVIDER: str = "openai"  # openai, google, local
    OPENAI_API_KEY: str = ""
    GOOGLE_API_KEY: str = ""
    OPENAI_EMBEDDING_MODEL: str = "text-embedding-3-large"

    # Qdrant Vector DB
    QDRANT_URL: str = "http://localhost:6333"
    QDRANT_API_KEY: str = ""

    # Celery (Optional - only used if USE_CELERY=True and Redis available)
    CELERY_BROKER_URL: str = "redis://localhost:6379/1"
    CELERY_RESULT_BACKEND: str = "redis://localhost:6379/2"

    # CORS
    CORS_ORIGINS: List[str] = [
        "http://localhost:3000",
        "http://localhost:3001",
    ]

    # Feature Flags
    BANGLA_ENABLED: bool = True

    class Config:
        env_file = ".env"
        case_sensitive = True


settings = Settings()
