from functools import lru_cache
from typing import List

from pydantic import Field, field_validator
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=(".env", "../.env"),
        env_file_encoding="utf-8",
        extra="ignore",
    )

    app_name: str = "Controle de Gastos Pessoais"
    env: str = "local"
    database_url: str = "sqlite:///./app.db"
    auth_required: bool = False
    jwt_secret_key: str = "change-me"
    jwt_algorithm: str = "HS256"
    access_token_expire_minutes: int = 1440
    cors_origins: List[str] = Field(default_factory=list)
    log_level: str = "INFO"
    demo_user_email: str = "demo@local"
    demo_user_name: str = "Demo User"
    demo_user_password: str = "demo"

    @field_validator("cors_origins", mode="before")
    @classmethod
    def parse_cors_origins(cls, value: object) -> List[str]:
        if value is None:
            return []
        if isinstance(value, list):
            return value
        if isinstance(value, str):
            return [item.strip() for item in value.split(",") if item.strip()]
        return []


@lru_cache
def get_settings() -> Settings:
    settings = Settings()
    if settings.env == "local" and not settings.cors_origins:
        settings.cors_origins = ["http://localhost:5173", "http://127.0.0.1:5173"]
    return settings
