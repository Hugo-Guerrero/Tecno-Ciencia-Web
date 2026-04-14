"""
Configuración de Base de Datos
"""

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from os import getenv


def init_db():
    """Inicializar base de datos creando todas las tablas"""
    from .config import settings
    from .models import Base
    
    engine = create_engine(
        settings.DATABASE_URL,
        connect_args={"check_same_thread": False} if "sqlite" in settings.DATABASE_URL else {}
    )
    
    Base.metadata.create_all(bind=engine)
    print("✓ Base de datos inicializada correctamente")
    return engine


# Crear engine
from .config import settings

engine = create_engine(
    settings.DATABASE_URL,
    connect_args={"check_same_thread": False} if "sqlite" in settings.DATABASE_URL else {}
)

# Crear Session Factory
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


def get_db():
    """Obtener sesión de base de datos para inyección de dependencias"""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
