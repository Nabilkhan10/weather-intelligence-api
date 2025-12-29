"""Configuration settings for the application."""

import os
from pydantic_settings import BaseSettings
from typing import Optional


class Settings(BaseSettings):
    """Application settings loaded from environment variables."""
    
    # API Configuration
    visual_crossing_key: str
    visual_crossing_base_url: str = "https://weather.visualcrossing.com/VisualCrossingWebServices/rest/services/timeline"
    
    # Cache Configuration
    cache_ttl: int = 300  # 5 minutes in seconds
    cache_type: str = "memory"  # "memory" or "redis"
    redis_url: Optional[str] = None  # e.g., "redis://localhost:6379"
    
    # Rate Limiting
    rate_limit_per_minute: int = 60
    rate_limit_per_hour: int = 1000
    
    # Application
    environment: str = "development"
    debug: bool = False
    
    # Logging
    log_level: str = "INFO"
    
    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"
        case_sensitive = False


# Global settings instance
settings = Settings()

