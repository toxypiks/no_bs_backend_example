from typing import Literal
from os.path import exists
from pprint import pprint
from pydantic import root_validator
from pydantic_settings import BaseSettings

Dbs = Literal['oracle', 'postgres']


class DbConfig(BaseSettings):
    # Postgres DB for application
    postgres_database_url: str = "https://127.0.0.1:5000"

    # which db to use for data/querying
    datasource: Dbs = 'postgres'

    # this parameter is used for automated tests
    # it overrides the commit method in the session object
    # with the rollback method
    rollback_on_commit: bool = False

    class Config:
        # set path for access outside app-dir or inside
        env_prefix = 'db_'
        env_file = "app/.env" if exists("app/.env") else ".env"


if __name__ == '__main__':
    pprint(DbConfig().dict())
