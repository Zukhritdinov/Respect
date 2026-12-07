from pydantic import Field, SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env")
    admin_api_key: SecretStr = Field(min_length=20)
    database_url: str = "sqlite:///shop.db"


settings = Settings()
