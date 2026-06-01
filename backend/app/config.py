import os
from functools import lru_cache
from pathlib import Path
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    """Application settings."""
    
    # Debug
    debug: bool = os.getenv("DEBUG", "False").lower() == "true"
    log_level: str = os.getenv("LOG_LEVEL", "info")
    
    # Database
    database_url: str = os.getenv(
        "DATABASE_URL", 
        "sqlite:///./ai_transcriber.db"
    )
    
    # Model Configuration
    whisper_model: str = os.getenv("WHISPER_MODEL", "small")
    use_cuda: str = os.getenv("USE_CUDA", "auto")
    max_upload_size: int = int(os.getenv("MAX_UPLOAD_SIZE", 500_000_000))
    
    # API Configuration
    api_host: str = os.getenv("API_HOST", "0.0.0.0")
    api_port: int = int(os.getenv("API_PORT", 8000))
    api_cors_origins: list = os.getenv(
        "API_CORS_ORIGINS",
        "http://localhost:5173,http://localhost:3000"
    ).split(",")
    
    # File Storage
    upload_dir: str = os.getenv("UPLOAD_DIR", "./uploads")
    temp_dir: str = os.getenv("TEMP_DIR", "./temp")
    
    class Config:
        env_file = ".env"
        case_sensitive = False
    
    def __init__(self, **data):
        super().__init__(**data)
        # Create directories if they don't exist
        Path(self.upload_dir).mkdir(parents=True, exist_ok=True)
        Path(self.temp_dir).mkdir(parents=True, exist_ok=True)


@lru_cache()
def get_settings() -> Settings:
    """Get cached settings instance."""
    return Settings()
