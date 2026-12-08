import bcrypt

from database.database_manager import (
    DatabaseManager
)


class AuthManager:

    def __init__(self):

        self.database = (
            DatabaseManager()
        )

    # ==========================
    # HASH PASSWORD
    # ==========================

    def hash_password(

        self,

        password
    ):

        hashed = bcrypt.hashpw(

            password.encode(),

            bcrypt.gensalt()
        )

        return hashed.decode()

    # ==========================
    # VERIFY PASSWORD
    # ==========================

    def verify_password(

        self,

        password,

        hashed_password
    ):

        return bcrypt.checkpw(

            password.encode(),

            hashed_password.encode()
        )

    # ==========================
    # CHECK USER EXISTS
    # ==========================

    def user_exists(

        self,

        email
    ):

        user = self.database.fetch_one(

            """
            SELECT * FROM users
            WHERE email = ?
            """,

            (email,)
        )

        return user is not None

    # ==========================
    # CREATE USER
    # ==========================

    def create_user(

        self,

        username,

        email,

        password
    ):

        # CHECK EXISTING USER
        if self.user_exists(email):

            return False

        hashed_password = (
            self.hash_password(password)
        )

        self.database.execute(

            """
            INSERT INTO users (

                username,
                email,
                password,
                verified

            )

            VALUES (?, ?, ?, ?)
            """,

            (
                username,
                email,
                hashed_password,
                1
            )
        )

        return True

    # ==========================
    # LOGIN USER
    # ==========================

    def login_user(

        self,

        email,

        password
    ):

        user = self.database.fetch_one(

            """
            SELECT * FROM users
            WHERE email = ?
            """,

            (email,)
        )

        if not user:

            return False

        stored_password = user[3]

        
    
        verified = self.verify_password(
            password,
            stored_password
        )

        if verified:

            return {

                "id": user[0],

                "username": user[1],

                "email": user[2]
            }

        return None

    # ==========================
    # UPDATE PASSWORD
    # ==========================

    def update_password(

        self,

        email,

        new_password
    ):

        if not self.user_exists(email):
            return False

        hashed_password = (
            self.hash_password(
                new_password
            )
        )

        self.database.execute(

            """
            UPDATE users

            SET password = ?

            WHERE email = ?
            """,

            (
                hashed_password,
                email
            )
        )

        return True