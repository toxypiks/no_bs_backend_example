from os.path import exists
from pprint import pprint
from pydantic_settings import BaseSettings

class DjangoConfig(BaseSettings):
    db_engine: str = 'django.db.backends.postgresql'
    db_name: str = "ToDo"
    db_user: str = "ToDo"
    db_password: str = "ToDo"
    db_host: str = '127.0.0.1'
    db_port: int = 5432

    class Config:
        # set path for access outside app-dir or inside
        env_prefix = 'drf_'
        env_file = "app/.env" if exists("app/.env") else ".env"


if __name__ == '__main__':
    pprint(DjangoConfig().dict())
