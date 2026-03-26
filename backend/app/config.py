from pydantic_settings import BaseSettings
from functools import lru_cache


class Settings(BaseSettings):
    """Application settings loaded from environment variables."""

    # Database
    database_url: str = "postgresql://tmgdocs:tmgdocs@localhost:5432/tmg_docs"

    # App
    base_url: str = "http://localhost:3031"
    debug: bool = False
    cors_origins: list[str] = [
        "http://localhost:3031",
        "https://tmgdocs.themany.com",
    ]

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"


@lru_cache
def get_settings() -> Settings:
    return Settings()
