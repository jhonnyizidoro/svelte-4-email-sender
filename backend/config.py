from pathlib import Path

from pydantic import AmqpDsn
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=Path(__file__).with_name(".env"),
        extra="ignore",  # RABBITMQ_* are only used by Docker Compose and to build the broker URL
    )

    celery_broker_url: AmqpDsn
    smtp_host: str
    smtp_port: int


# Not Settings(): type checkers would ask for the values that come from .env
settings = Settings.model_validate({})
