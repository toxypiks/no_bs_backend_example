from datetime import datetime
from jose import jwt, jws
from typing import Optional


class TokenHandler:
    def __init__(self, secret_key, expire_time, db_session):
        self.secret_key = secret_key
        self._algorithm = "HS256"
        self.expire_time = expire_time
        self.db_session = db_session

    def create_access_token(self,  username):
        jwt_data_to_encode: dict = {'username': username}
        expire = datetime.utcnow() + self.expire_time

        jwt_data_to_encode.update({"exp": expire})
        encoded_jwt = jwt.encode(jwt_data_to_encode,
                                 self.secret_key,
                                 algorithm=self._algorithm)
        return encoded_jwt

    def verify(self, token) -> Optional[str]:
        """
        checks signatur of token, with secret key

        Parameters
        ----------
        token: bytes
            base64 encoded parts of token: <header>.<payload>.<signature>
        Returns payload as {} and None if signature is invalid
        TODO: check expire time in future
        """
        print("Hier verify von token_handler")
        if jws.verify(token, self.secret_key, self._algorithm):
            payload = jwt.decode(token, options={"verify_signature": False}, key=self.secret_key)
            print(payload)
            if "username" in payload.keys():
                username = payload["username"]
                return username
        self.db_session.logout()
        return None
