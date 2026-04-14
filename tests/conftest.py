"""
Configuración de fixtures para tests
"""

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

# Importar desde backend
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent.parent))

from backend.main import app
from backend.database import get_db, Base
from backend.models import Usuario, Producto, Pedido

# Crear BD de prueba en memoria
SQLALCHEMY_DATABASE_URL = "sqlite:///./test.db"

engine = create_engine(
    SQLALCHEMY_DATABASE_URL,
    connect_args={"check_same_thread": False}
)
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


def override_get_db():
    """Usar BD de prueba"""
    try:
        db = TestingSessionLocal()
        yield db
    finally:
        db.close()


# Reemplazar la dependencia de BD con la de prueba
app.dependency_overrides[get_db] = override_get_db


@pytest.fixture(scope="function")
def db():
    """Fixture que proporciona una sesión de BD para tests"""
    # Crear todas las tablas
    Base.metadata.create_all(bind=engine)
    
    yield TestingSessionLocal()
    
    # Limpiar después del test
    Base.metadata.drop_all(bind=engine)


@pytest.fixture(scope="function")
def client():
    """Fixture que proporciona un cliente de prueba"""
    Base.metadata.create_all(bind=engine)
    
    yield TestClient(app)
    
    Base.metadata.drop_all(bind=engine)


@pytest.fixture
def sample_usuario(db):
    """Fixture que crea un usuario de prueba"""
    usuario = Usuario(
        nombre="Test Usuario",
        email="test@example.com",
        contraseña="test123"
    )
    db.add(usuario)
    db.commit()
    db.refresh(usuario)
    return usuario


@pytest.fixture
def sample_producto(db):
    """Fixture que crea un producto de prueba"""
    producto = Producto(
        nombre="Test Producto",
        descripcion="Producto de prueba",
        precio=10000000,
        stock=10
    )
    db.add(producto)
    db.commit()
    db.refresh(producto)
    return producto


@pytest.fixture
def sample_pedido(db, sample_usuario):
    """Fixture que crea un pedido de prueba"""
    pedido = Pedido(
        usuario_id=sample_usuario.id,
        total=10000000,
        estado="pendiente"
    )
    db.add(pedido)
    db.commit()
    db.refresh(pedido)
    return pedido
