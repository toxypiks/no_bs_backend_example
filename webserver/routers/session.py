from fastapi import (
    HTTPException,
    Depends,
    APIRouter,
    status,
    Request
)

from models.user_login import UserLogin
from database.database_login import DatabaseLogin
from fastapi.encoders import jsonable_encoder
from fastapi.responses import JSONResponse
from token_handler import TokenHandler
from middleware.role_management import RoleManagement, RoleManagementWrapper


class Session:
    def __init__(self,
                 login_db: DatabaseLogin,
                 token_handler: TokenHandler):
        self.login_db = login_db
        self.token_handler = token_handler
        role_manager = RoleManagement(token_handler)
        jwt_role_check = RoleManagementWrapper(role_manager)
        self._router = APIRouter(
            prefix="/session",
            tags=['session'],
        )
        self._router.add_api_route(
            "/login",
            self.login,
            methods=["POST"]
        )
        self._router_logout = APIRouter(
            prefix="/session_logout",
            tags=['session_logout'],
            dependencies=[Depends(jwt_role_check)]
        )
        self._router_logout.add_api_route(
            "/logout",
            self.logout,
            methods=["GET"]
        )

    def get_router(self):
        return self._router

    def get_logout_router(self):
        return self._router_logout

    def login(self, user: UserLogin):
        if (self.login_db.login(user)):
            # login succesful -> create token
            access_token = self.token_handler.create_access_token(user.username)
            json_compatible_item_data = jsonable_encoder(
                {"token": access_token}
            )
            return JSONResponse(content=json_compatible_item_data)
        return JSONResponse(
            content='{"msg":"username or password is incorrect"}',
            status_code=401)

    def logout(self, request: Request):
        username = request.state.username
        if (self.login_db.logout(username)):
            return JSONResponse(
                content='{"msg": "user logged out"}',
                status_code=200)
        return JSONResponse(
            content='{"msg": no session for user in session dict}',
            status_code=401)
