"""
Application Configuration

Configuración centralizada usando Pydantic Settings.
Lee variables de entorno y proporciona valores por defecto.
"""
import os
from typing import Optional
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """
    Application settings con validación de Pydantic.
    
    Las variables se leen automáticamente desde:
    1. Variables de entorno
    2. Archivo .env (si existe)
    3. Valores por defecto
    """
    
    # Application
    app_name: str = "E-commerce Evolution API"
    app_version: str = "1.0.0 - Stage 2"
    environment: str = "development"
    debug: bool = True
    
    # Database
    database_url: str = "sqlite+aiosqlite:///./ecommerce.db"
    
    # JWT Authentication (Stage 2)
    secret_key: str = "your-secret-key-change-this-in-production-min-32-chars"
    algorithm: str = "HS256"
    access_token_expire_minutes: int = 30
    
    # CORS
    cors_origins: list[str] = ["http://localhost:5173", "http://localhost:3000"]
    
    # API Configuration
    api_host: str = "0.0.0.0"
    api_port: int = 8000
    
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False
    )
    
    def get_database_url(self) -> str:
        """Get database URL for SQLAlchemy"""
        return self.database_url
    
    def is_production(self) -> bool:
        """Check if running in production"""
        return self.environment.lower() == "production"
    
    def is_development(self) -> bool:
        """Check if running in development"""
        return self.environment.lower() == "development"


# Global settings instance
settings = Settings()


# Helper functions
def get_settings() -> Settings:
    """
    Dependency para FastAPI.
    
    Example:
        @router.get("/")
        async def endpoint(settings: Settings = Depends(get_settings)):
            pass
    """
    return settings
