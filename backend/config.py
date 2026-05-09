# config.py
import os
from pydantic import BaseSettings

class Settings(BaseSettings):
    # Database URLs
    POSTGRES_URL: str = os.getenv("POSTGRES_URL", "postgresql://user:password@localhost:5432/research_db")
    MONGODB_URL: str = os.getenv("MONGODB_URL", "mongodb://localhost:27017/research_db")
    # JWT Secret
    JWT_SECRET: str = os.getenv("JWT_SECRET", "super-secret-key")
    # Other settings
    DEBUG: bool = os.getenv("DEBUG", "true") == "true"

settings = Settings()
