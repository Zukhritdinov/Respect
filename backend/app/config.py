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
    def async_database_url(self) -> str:
        """Ilova uchun (asyncpg). Neon/Render beradigan `postgresql://...?sslmode=require` ham qabul qilinadi."""
        return db_url(self.database_url, "asyncpg")

    @property
    def sync_database_url(self) -> str:
        """alembic uchun (psycopg2)."""
        return db_url(self.database_url, "psycopg2")

    @property
    def origins(self) -> list[str]:
        return [o.strip() for o in self.cors_origins.split(",") if o.strip()]


def db_url(url: str, driver: str) -> str:
    """Baza manzilini kerakli drayverga moslash.

    Hosting (Neon, Render) manzilni `postgres://` yoki `postgresql://` ko'rinishida, libpq parametrlari bilan
    (`sslmode=require&channel_binding=require`) beradi. psycopg2 (libpq) ularni tushunadi; asyncpg esa
    `sslmode` ni bilmaydi — unga `ssl=require` kerak, `channel_binding` esa olib tashlanadi.
    SQLite manzili o'zgarmaydi.
    """
    if url.startswith("sqlite"):
        return url
    scheme, sep, rest = url.partition("://")
    if not sep or scheme.split("+")[0] not in ("postgres", "postgresql"):
        return url
    base, _, query = rest.partition("?")
    params = [p for p in query.split("&") if p]
    if driver == "asyncpg":
        moslangan = []
        for p in params:
            key, _, val = p.partition("=")
            if key == "sslmode":
                moslangan.append(f"ssl={val}")
            elif key != "channel_binding":
                moslangan.append(p)
        params = moslangan
    return f"postgresql+{driver}://{base}" + ("?" + "&".join(params) if params else "")


@lru_cache
def get_settings() -> Settings:
    s = Settings()
    if s.env == "prod" and s.secret_key.startswith("dev-secret"):
        raise RuntimeError("Productionda SECRET_KEY ni almashtirish shart!")
    return s
