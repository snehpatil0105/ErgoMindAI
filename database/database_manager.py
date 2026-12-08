import sqlite3
from pathlib import Path

class DatabaseManager:

    def __init__(self):

        db_path = Path(__file__).resolve().parent / "ergomind.db"

        self.connection = sqlite3.connect(str(db_path))

        self.cursor = self.connection.cursor()

        self.create_tables()

    # ==========================
    # CREATE TABLES
    # ==========================

    def create_tables(self):

        self.cursor.execute(
            """

            CREATE TABLE IF NOT EXISTS users (

                id INTEGER PRIMARY KEY AUTOINCREMENT,

                username TEXT NOT NULL,

                email TEXT UNIQUE NOT NULL,

                password TEXT NOT NULL,

                verified INTEGER DEFAULT 0,

                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )

            """
        )

        self.connection.commit()

    # ==========================
    # EXECUTE QUERY
    # ==========================

    def execute(

        self,

        query,

        values=()
    ):

        self.cursor.execute(

            query,

            values
        )

        self.connection.commit()

    # ==========================
    # FETCH ONE
    # ==========================

    def fetch_one(

        self,

        query,

        values=()
    ):

        self.cursor.execute(

            query,

            values
        )

        return self.cursor.fetchone()

    # ==========================
    # FETCH ALL
    # ==========================

    def fetch_all(

        self,

        query,

        values=()
    ):

        self.cursor.execute(

            query,

            values
        )

        return self.cursor.fetchall()