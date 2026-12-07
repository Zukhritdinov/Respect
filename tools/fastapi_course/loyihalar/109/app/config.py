from functools import lru_cache

from pydantic import Field, SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    secret_key: SecretStr = Field(min_length=32)
    admin_password: SecretStr = Field(min_length=12)
    admin_username: str = "admin"
    database_url: str = "sqlite+aiosqlite:///./shoppro.db"
    access_token_minutes: int = 30


@lru_cache
def get_settings() -> Settings:
    return Settings()
