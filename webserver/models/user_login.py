from pydantic import BaseModel, Field, validator
from pydantic_settings import BaseSettings

class UserLogin(BaseModel):
    username: str
    password_hash: str
