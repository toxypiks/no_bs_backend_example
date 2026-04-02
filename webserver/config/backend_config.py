# Hier werden allgemeine Configs eingetragen
from typing import Set, Optional
from os.path import exists
from pprint import pprint
from pydantic_settings import BaseSettings
from config.database import DbConfig
from config.django import DjangoConfig


class Config(BaseSettings):
    # prefix for .env-file 'app_'
    debug: bool = False
    prod: bool = True

    # prefix for all routes
    api_prefix: str = "/api/v1"

    host: str = '0.0.0.0'
    port: int = 8000
    test_username: str = "user"
    test_password: str = "pass"
    # allowed hosts
    allowed_origins: Set[str] = set(["http://0.0.0.0:8080"])

    # account to be used with automated tests
    # only stored in .env
    test_username: Optional[str]
    test_password: Optional[str]

    # include db-config
    db: DbConfig = DbConfig()

    # django (rest framework) config
    drf: DjangoConfig = DjangoConfig()

    class Config:
        # set path for access outside app-dir or inside
        env_prefix = 'app_'
        env_file = "app/.env" if exists("app/.env") else ".env"


if __name__ == '__main__':
    config = Config()
    pprint(config.dict())
