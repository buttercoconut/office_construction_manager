# config.py
from pydantic import BaseSettings, Field

class Settings(BaseSettings):
    PROJECT_NAME: str = Field("Office Construction Manager", env="PROJECT_NAME")
    VERSION: str = Field("0.1.0", env="VERSION")
    DATABASE_URL: str = Field("postgresql+asyncpg://postgres:postgres@db:5432/office", env="DATABASE_URL")
    SECRET_KEY: str = Field("supersecret", env="SECRET_KEY")
    ALGORITHM: str = Field("HS256", env="ALGORITHM")
    ACCESS_TOKEN_EXPIRE_MINUTES: int = Field(30, env="ACCESS_TOKEN_EXPIRE_MINUTES")

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"

settings = Settings()
