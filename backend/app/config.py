from functools import lru_cache
from pathlib import Path

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    env: str = "dev"  # dev | test | prod
    database_url: str = "sqlite+aiosqlite:///./respect.db"
    secret_key: str = "dev-secret-faqat-o'rganish-uchun-almashtiring"
    access_token_minutes: int = 15
    refresh_token_days: int = 30
    reset_token_minutes: int = 30

    frontend_url: str = "http://localhost:5173"
    cors_origins: str = "http://localhost:5173"
    trust_proxy: bool = False

    rate_limit_enabled: bool = True

    resend_api_key: str | None = None
    mail_from: str = "Respect School <no-reply@example.com>"

    admin_email: str | None = None
    admin_username: str = "admin"
    admin_password: str | None = None

    content_dir: Path = Path(__file__).resolve().parent.parent / "content"

    @property
    def origins(self) -> list[str]:
        return [o.strip() for o in self.cors_origins.split(",") if o.strip()]


@lru_cache
def get_settings() -> Settings:
    s = Settings()
    if s.env == "prod" and s.secret_key.startswith("dev-secret"):
        raise RuntimeError("Productionda SECRET_KEY ni almashtirish shart!")
    return s
