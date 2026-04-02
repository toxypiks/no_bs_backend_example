from os import path
import uvicorn

from config.backend_config import Config
from datetime import timedelta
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
    db_login = DatabaseLogin(dbi, "DatabaseLogin")
    backend = Backend(dbi, db_login, config)

    uvicorn.run(backend.get_app(), host=config.host, port=config.port)


if __name__ == '__main__':
    main()
