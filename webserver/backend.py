from fastapi import (
    FastAPI,
    Request,
    status
)
from fastapi.responses import JSONResponse, RedirectResponse
from fastapi.middleware.cors import CORSMiddleware
from fastapi.middleware.wsgi import WSGIMiddleware
from fastapi.staticfiles import StaticFiles

from database.database_interface import DatabaseInterface
from database.database_login import DatabaseLogin
from config.backend_config import Config
from token_handler import TokenHandler

from routers.session import Session

class Backend:
    """
    A class to represent the backend.

    ...

    """
    def __init__(self,
                 dbi: DatabaseInterface,
                 db_login: DatabaseLogin,
                 config: Config,
                 token_handler: TokenHandler):
        """
        Constructs all necessary attributes for the backend object.

        Parameters
        ----------
            dbi : object of DatabaseInterface class
            login_dbi : object of DatabaseLoginInterface class
            config : object of Config class
            token_handler : object of Tokenhandler class
        """
        self.dbi = dbi
        self.config = config
        self.app = FastAPI(
            title="no bs backend API",
            description="backend functionalities for the no bs website",
            swagger_ui_parameters={"persistAuthorization": True}
        )

        # allowing cors
        self.app.add_middleware(
            CORSMiddleware,
            allow_origins=["*"],
            allow_credentials=True,
            allow_methods=["*"],
            allow_headers=["*"],
        )

        API_PREFIX = config.api_prefix

        #set up routers
        session_router = Session(db_login, token_handler)
        self.app.include_router(session_router.get_router())
        #self.app.include_router(session_router.get_logout_router())

    def get_app(self):
        return self.app
