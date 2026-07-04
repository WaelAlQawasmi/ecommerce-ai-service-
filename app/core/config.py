from functools import lru_cache
from typing import List

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_name: str = "ecommerce-ai-service"
    app_env: str = "dev"
    debug: bool = False
    db_host: str = "localhost"
    db_name: str = "ecommerce"
    db_username: str = "root"
    db_password: str = "root"
    db_port: int = 3306
    db_driver: str = "mysql+pymysql"
    database_url: str | None = None
    db_pool_size: int = 10
    db_max_overflow: int = 20
    db_pool_timeout: int = 30
    db_pool_recycle: int = 1800
    auth_public_key: str = ""
    auth_private_key: str = ""
    auth_issuer: str = "auth-service"
    auth_algorithm: str = "RS256"
    allowed_hosts: List[str] = ["*"]

    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    @property
    def resolved_database_url(self) -> str:
        if self.database_url:
            return self.database_url

        return (
            f"{self.db_driver}://{self.db_username}:{self.db_password}@"
            f"{self.db_host}:{self.db_port}/{self.db_name}"
        )


@lru_cache()
def get_settings() -> Settings:
    return Settings()
