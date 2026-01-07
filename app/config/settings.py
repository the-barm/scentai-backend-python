from pydantic_settings import BaseSettings
from typing import List


class Settings(BaseSettings):
    # Server Configuration
    HOST: str = "0.0.0.0"
    PORT: int = 8080
    DEBUG: bool = False
    
    # Application
    APP_NAME: str = "ScentAI"
    APP_VERSION: str = "1.0.0"
    
    # AI Provider Configuration
    AI_PROVIDER: str = "openai"
    OPENAI_API_KEY: str = "your-api-key-here"
    OPENAI_MODEL: str = "gpt-4"
    OPENAI_API_URL: str = "https://api.openai.com/v1/chat/completions"
    
    # Local AI Configuration
    LOCAL_AI_URL: str = "http://localhost:11434/api/generate"
    LOCAL_AI_MODEL: str = "llama2"
    
    # CORS Configuration
    CORS_ORIGINS: str = "http://localhost:3000", "http://localhost:8080"
    
    class Config:
        env_file = ".env"
        case_sensitive = True

    @property
    def cors_origins_list(self) -> List[str]:
        """Convert comma-separated CORS origins to list"""
        return [origin.strip() for origin in self.CORS_ORIGINS.split(",")]

settings = Settings()
