from sqlmodel import SQLModel, Field


class UserData(SQLModel, table=True):
    __tablename__ = 'user_data'
    username: str = Field(primary_key=True)
    password: str
