"""
Application configuration using Pydantic Settings.
Reads from environment variables and/or .env file.
"""

from pydantic_settings import BaseSettings
from typing import List


class Settings(BaseSettings):
    """Global application settings, sourced from environment variables."""

    # ── Database ──────────────────────────────────────────────
    POSTGRES_USER: str = "vedic_user"
    POSTGRES_PASSWORD: str = "vedic_secret_password_change_me"
    POSTGRES_DB: str = "vedic_astrology"
    POSTGRES_HOST: str = "db"
    POSTGRES_PORT: int = 5432
    DATABASE_URL: str = ""

    # ── JWT ────────────────────────────────────────────────────
    JWT_SECRET_KEY: str = "super-secret-jwt-key-change-me-in-production"
    JWT_ALGORITHM: str = "HS256"
    JWT_EXPIRATION_MINUTES: int = 1440  # 24 hours

    # ── Server ─────────────────────────────────────────────────
    BACKEND_HOST: str = "0.0.0.0"
    BACKEND_PORT: int = 8000
    CORS_ORIGINS: str = "http://localhost:3000"

    # ── Swiss Ephemeris ────────────────────────────────────────
    EPHE_PATH: str = "/usr/share/swisseph/ephe"

    @property
    def database_url(self) -> str:
        """Construct the async database URL."""
        if self.DATABASE_URL:
            return self.DATABASE_URL
        return (
            f"postgresql+asyncpg://{self.POSTGRES_USER}:{self.POSTGRES_PASSWORD}"
            f"@{self.POSTGRES_HOST}:{self.POSTGRES_PORT}/{self.POSTGRES_DB}"
        )

    @property
    def cors_origins_list(self) -> List[str]:
        """Parse CORS origins into a list."""
        return [origin.strip() for origin in self.CORS_ORIGINS.split(",")]

    class Config:
        env_file = ".env"
        case_sensitive = True


# Singleton settings instance
settings = Settings()
