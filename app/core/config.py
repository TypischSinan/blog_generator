from pydantic_settings import BaseSettings, SettingsConfigDict
from typing import Optional
import os

class Settings(BaseSettings):
    # API Configuration
    PROJECT_NAME: str = "AI Blog Generator API"
    API_V1_STR: str = "/api/v1"
    
    # LLM Configuration
    # Supports "openai" or "groq"
    LLM_PROVIDER: str = "groq" 
    GROQ_API_KEY: Optional[str] = None
    OPENAI_API_KEY: Optional[str] = None
    
    # Models
    GROQ_MODEL: str = "mixtral-8x7b-32768"
    OPENAI_MODEL: str = "gpt-4-turbo"
    
    # Image Configuration (Pollinations)
    POLLINATIONS_BASE_URL: str = "https://gen.pollinations.ai/image/" # New unified API
    POLLINATIONS_API_KEY: Optional[str] = None
    POLLINATIONS_MODEL: str = "flux" # Example: 'flux', 'seedream', etc.
    
    # Content Configuration
    BASE_THEME: str = "Fahrrad"
    GENERATION_INTERVAL_HOURS: int = 8
    LANGUAGE: str = "German" # For Google News RSS: 'de', 'en', etc.
    RSS_REGION: str = "DE" # For Google News RSS: 'DE', 'US', etc.
    ARTICLE_LENGTH: str = "approx. 1000 words" # Flexible string for LLM
    MIN_EXTERNAL_LINKS: int = 5
    
    # Image Generation
    IMAGE_WIDTH: int = 1280
    IMAGE_HEIGHT: int = 720
    IMAGE_STYLE: str = "realistic cinematic, professional photography, high resolution, no text, no labels, no typography"
    
    # Storage
    STORAGE_DIR: str = "storage"
    
    model_config = SettingsConfigDict(env_file=".env", case_sensitive=True, extra="ignore")

settings = Settings()

# Ensure storage directory exists
os.makedirs(settings.STORAGE_DIR, exist_ok=True)
