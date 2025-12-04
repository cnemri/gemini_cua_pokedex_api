import os
from typing import Literal
from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    # Project Config
    PROJECT_NAME: str = "Pokemon Scraper"
    VERSION: str = "1.0.0"
    
    # Google Vertex AI Config
    USE_VERTEXAI: bool = True
    VERTEXAI_PROJECT: str
    VERTEXAI_LOCATION: str
    
    # Optional: API Key fallback
    GEMINI_API_KEY: str | None = None
    
    # Browser Config
    PLAYWRIGHT_HEADLESS: bool = True
    PLAYWRIGHT_SCREEN_WIDTH: int = 1440
    PLAYWRIGHT_SCREEN_HEIGHT: int = 900
    
    # Model Config
    GEMINI_MODEL_NAME: str = "gemini-2.5-computer-use-preview-10-2025"

    model_config = SettingsConfigDict(env_file=".env", env_ignore_empty=True, extra="ignore")

settings = Settings()
