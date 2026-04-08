from fastapi import Header, Security, Request
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from token_handler import TokenHandler


class RoleManagement:
    def __init__(self, token_handler: TokenHandler):
        self.name = "role management"
        self.token_handler = token_handler

    def verify_token(
            self,
            request: Request):
            # credentials: HTTPAuthorizationCredentials = Security(HTTPBearer())):
        bearer_token = request.headers.get('Authorization')
        print("bearer_token: {}".format(bearer_token))
        token = bytes(bearer_token.removeprefix('Bearer '), 'ascii')
        print("token: {}".format(token))
        username = self.token_handler.verify(token)
        print("name: {} \n token: {}, valid: {}".format(
              self.name, bearer_token, username))
        return username


class RoleManagementWrapper:
    def __init__(self, role_manager: RoleManagement):
        self.role_manager = role_manager

    def __call__(self, request: Request):
        username = self.role_manager.verify_token(request)
        if username:
            request.state.username = username
        else:
            raise HTTPException(status_code=400, detail="X-Token header invalid")
