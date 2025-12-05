import os
from pydantic import BaseSettings


class Settings(BaseSettings):
PROJECT_NAME: str = "Robot Management API"
SECRET_KEY: str = os.getenv("SECRET_KEY", "supersecretkey")
ACCESS_TOKEN_EXPIRE_MINUTES: int = 60
DATABASE_URL: str = os.getenv("DATABASE_URL", "sqlite:///./robot.db")


settings = Settings()