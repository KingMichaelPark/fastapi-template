import os


class PostgresConfig:
    USER = os.environ.get("POSTGRES_USER", "postgres")
    PASSWORD = os.environ.get("POSTGRES_PASSWORD", "postgres")
    DB = os.environ.get("POSTGRES_DB", "app")
    HOST = os.environ.get("POSTGRES_HOST", "localhost")
    PORT = os.environ.get("POSTGRES_PORT", "5432")

    @property
    def DATABASE_URL(self) -> str:
        # Use postgresql+asyncpg for async SQLAlchemy
        return f"postgresql+asyncpg://{self.USER}:{self.PASSWORD}@{self.HOST}:{self.PORT}/{self.DB}"


config = PostgresConfig()
