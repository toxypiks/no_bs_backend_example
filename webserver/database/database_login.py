from models.user_login import UserLogin
from database.database_interface import DatabaseInterface


class DatabaseLogin:
    """
    A class to represent the database login interface

    ...

    """
    def __init__(self, db: DatabaseInterface, name):
        """
        Constructs all necessary attributes for the database login object

        Parameters
        ----------
            db : DatabaseInterface
                object of DatabaseInterface class
            name : str
                name of database
        """
        self.db = db

    def get_name(self):
        """
        Returns name of db
        """
        return self.name

    def login(self, user: UserLogin):
        """
        Calls login function from db interface

            Parameters:
                user (UserLogin): An instance of the UserLogin class

            Returns:
                True or False (bool): If user is found or not
        """
        return self.db.login(user.username, user.password_hash)

    def logout(self, username):
        return self.db.logout(username)
