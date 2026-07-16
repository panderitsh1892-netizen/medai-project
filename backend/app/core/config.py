from pydantic_settings import BaseSettings, SettingsConfigDict
from typing import List

class Settings(BaseSettings):
    PROJECT_NAME: str = "MedAI API"
    VERSION: str = "1.0.0"
    API_V1_STR: str = "/api/v1"
    BACKEND_CORS_ORIGINS: List[str] = ["http://localhost:5173", "http://localhost:3000"]

    POSTGRES_USER: str = "medai_user"
    POSTGRES_PASSWORD: str = "medai_secure_password"
    POSTGRES_HOST: str = "localhost"
    POSTGRES_PORT: str = "5432"
    POSTGRES_DB: str = "medai_db"
    
    # --- NEW ADDITIONS ---
    SECRET_KEY: str = "fallback_secret_key_if_env_is_missing"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 1440 # 24 hours


    #REDIS

    REDIS_HOST: str = "localhost"
    REDIS_PORT: str = "6379"

    # Qdrant Settings
    QDRANT_HOST: str = "localhost"
    QDRANT_PORT: int = 6333

    # Gemini API Key (Loaded from environment or .env)
    GEMINI_API_KEY: str = ""


    @property
    def async_database_uri(self) -> str:
        return f"postgresql+asyncpg://{self.POSTGRES_USER}:{self.POSTGRES_PASSWORD}@{self.POSTGRES_HOST}:{self.POSTGRES_PORT}/{self.POSTGRES_DB}"


    @property
    def redis_url(self) -> str:
        return f"redis://{self.REDIS_HOST}:{self.REDIS_PORT}/0"


    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", case_sensitive=True, extra="ignore")

settings = Settings()