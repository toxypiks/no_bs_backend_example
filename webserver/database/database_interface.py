from sqlmodel import Session, create_engine, select
from models.user_login import UserLogin
from db_schemas.user_data import UserData


class DatabaseInterface:
    def __init__(self):
        pass

    def login(username, password):
        pass

    def execute(self, sql_statement, username):
        pass

    def query(self, query, username):
        pass


class DatabasePostgresSession(DatabaseInterface):
    def __init__(self):
        self.user_session = {}

    def login(self, username, user_password):
        self.name = "no_bs_user"
        host = "127.0.0.1"
        port = 5432
        db_name = "no_bs"
        self.engine = create_engine(
            'postgresql://{}:{}@{}:{}/{}'.format(
                'no_bs', '', host, port, db_name))

        sql_statement = select(UserData).where(UserData.username == username).where(UserData.password == user_password)

        with Session(self.engine) as session:
            res = session.exec(sql_statement)
            if res:
                # session erstellen aus engine sqlmodel.session
                # session in dict speichern
                orm_session = Session(self.engine)

                self.user_session[username] = orm_session
                return True
            else:
                return False
        return False

    def query(self, sql_statement, username):
        rows = []
        session = self.user_session[username]
        for row in session.exec(sql_statement):
            rows.append(row)
        return rows

    # def change_pwd(self, user_data: UserLogin):
        # with self.engine.connect() as conn:
            # update_status = conn.execute("UPDATE users SET password = '{}' WHERE first_name = '{}';".format(user_data.password_hash, user_data.user_name))
            # if update_status.rowcount == 1:
                # return True
        # return False

    def get_users(self):
        """
        Creates connection to db with engine and executes query

            Returns:
                data(List[users]): all entities from users table

        """
        data = []
        with self.engine.connect() as conn:
            for value in conn.execute("SELECT * FROM users;"):
                data.append(value)
        return data

    def logout(self, username):
        if username in self.user_session.keys():
            del self.user_session[username]
            for user in self.user_session:
                print(user)
            return True
        return False
