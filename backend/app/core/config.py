from pydantic_settings import BaseSettings, SettingsConfigDict
from typing import List

class Settings(BaseSettings):
    """
    Application settings, loaded from environment variables.
    Pydantic automatically validates these values.
    """
    PROJECT_NAME: str = "MedAI API"
    VERSION: str = "1.0.0"
    API_V1_STR: str = "/api/v1"
    
    # CORS setup (Allow frontend to communicate with backend)
    BACKEND_CORS_ORIGINS: List[str] = [
        "http://localhost:5173",  # Default Vite React port
        "http://localhost:3000",
    ]

    # Model configuration tells Pydantic where to find the .env file
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=True,
        extra="ignore" # Ignore extra variables in .env that aren't defined here
    )

# Instantiate settings to be used across the app
settings = Settings()