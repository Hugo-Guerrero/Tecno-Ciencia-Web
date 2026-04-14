"""
Configuración de la aplicación
"""

from pydantic_settings import BaseSettings
from typing import Optional


class Settings(BaseSettings):
    """Configuración global de la aplicación"""
    
    # API
    APP_NAME: str = "API REST - Proyecto Final"
    APP_VERSION: str = "1.0.0"
    DEBUG: bool = True
    HOST: str = "0.0.0.0"
    PORT: int = 8000
    
    # Base de Datos
    DATABASE_URL: str = "sqlite:///./test.db"
    DATABASE_HOST: Optional[str] = None
    DATABASE_PORT: Optional[int] = None
    DATABASE_USER: Optional[str] = None
    DATABASE_PASSWORD: Optional[str] = None
    DATABASE_NAME: Optional[str] = None
    
    # CORS
    CORS_ORIGINS: str = "http://localhost,http://localhost:3000"
    
    @property
    def cors_origins_list(self) -> list:
        """Convertir string de CORS a lista"""
        return [origin.strip() for origin in self.CORS_ORIGINS.split(",")]
    
    class Config:
        env_file = ".env"
        extra = "ignore"  # Ignorar campos extras del .env


settings = Settings()
