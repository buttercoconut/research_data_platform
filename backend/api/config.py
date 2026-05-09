# backend/api/config.py
from pydantic import BaseSettings

class Settings(BaseSettings):
    PROJECT_NAME: str = "Research Data Platform"
    PROJECT_DESCRIPTION: str = "FastAPI backend for medical basic research data management"
    DATABASE_URL: str = "postgresql://user:password@localhost:5432/research_db"
    MONGO_URL: str = "mongodb://localhost:27017"
    MONGO_DB: str = "research_db"
    JWT_SECRET: str = "supersecret"
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30

settings = Settings()
