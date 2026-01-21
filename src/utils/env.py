import os
from typing import Self


class PostgresConfig:
    """Configuration settings for PostgreSQL database connection.

    Attributes:
        USER (str): Database user name.
        PASSWORD (str): Database user password.
        DB (str): Name of the database.
        HOST (str): Database server host.
        PORT (str): Database server port.
    """

    USER = os.environ.get("POSTGRES_USER", "postgres")
    PASSWORD = os.environ.get("POSTGRES_PASSWORD", "postgres")
    DB = os.environ.get("POSTGRES_DB", "app")
    HOST = os.environ.get("POSTGRES_HOST", "localhost")
    PORT = os.environ.get("POSTGRES_PORT", "5432")

    @property
    def database_url(self: Self) -> str:
        """Generate the asynchronous SQLAlchemy database connection URL.

        Returns:
            str: The formatted PostgreSQL connection string using asyncpg.
        """
        # Use postgresql+asyncpg for async SQLAlchemy
        return f"postgresql+asyncpg://{self.USER}:{self.PASSWORD}@{self.HOST}:{self.PORT}/{self.DB}"


config = PostgresConfig()
