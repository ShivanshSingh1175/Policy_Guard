"""
Configuration management using pydantic-settings
Loads environment variables from .env file
"""
from pydantic_settings import BaseSettings
from typing import Optional


class Settings(BaseSettings):
    """Application settings loaded from environment variables"""
    
    # MongoDB Configuration
    MONGO_URI: str = "mongodb://localhost:27017"
    MONGO_DB_NAME: str = "policyguard"
    
    # JWT Authentication
    JWT_SECRET_KEY: str
    JWT_ALGORITHM: str = "HS256"
    JWT_EXPIRE_MINUTES: int = 1440
    
    # LLM Configuration (Google Gemini)
    GEMINI_API_KEY: str
    LLM_MODEL: str = "gemini-pro"
    LLM_TEMPERATURE: float = 0.7
    
    # Firebase Configuration
    FIREBASE_PROJECT_ID: Optional[str] = None
    
    # Application Configuration
    APP_ENV: str = "development"
    DEBUG: bool = True
    
    # API Configuration
    API_V1_PREFIX: str = "/api/v1"
    MAX_UPLOAD_SIZE: int = 10 * 1024 * 1024  # 10MB
    
    # CORS Configuration
    CORS_ORIGINS: str = "http://localhost:5173,http://localhost:5174"
    
    # Pagination defaults
    DEFAULT_PAGE_SIZE: int = 50
    MAX_PAGE_SIZE: int = 200
    
    # ML Configuration
    MODELS_DIR: str = "models"
    ML_MIN_SAMPLES: int = 100
    ML_CONTAMINATION: float = 0.05
    
    class Config:
        env_file = ".env"
        case_sensitive = True


settings = Settings()
