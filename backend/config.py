from pathlib import Path

from pydantic import AmqpDsn, SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=Path(__file__).with_name(".env"),
        extra="ignore",  # .env also has values for Docker Compose and uvicorn
    )

    celery_broker_url: AmqpDsn
    smtp_host: str
    smtp_port: int
    jwt_secret: SecretStr


# Not Settings(): type checkers would ask for the values that come from .env
settings = Settings.model_validate({})
