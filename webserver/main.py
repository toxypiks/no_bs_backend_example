from os import path
import uvicorn

from config.backend_config import Config
from datetime import timedelta
from token_handler import TokenHandler
from database.database_interface import DatabaseInterface, DatabasePostgresSession
from database.database_login import DatabaseLogin
from backend import Backend


def main():
    """
    Main class which gets called first when program starts

    """
    # TODO config
    config = Config()

    expire_time = timedelta(minutes=30)
    dbi: DatabaseInterface = DatabasePostgresSession()
    token_handler = TokenHandler("888b3aa6f80f29d6c557c3d7e0799d8f430d47f1d4caeb747f39a7aa4e1b4a8f", expire_time, dbi)
    db_login = DatabaseLogin(dbi, "DatabaseLogin")
    backend = Backend(dbi, db_login, config, token_handler)

    uvicorn.run(backend.get_app(), host=config.host, port=config.port)


if __name__ == '__main__':
    main()
