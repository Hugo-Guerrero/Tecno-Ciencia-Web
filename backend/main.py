"""
API REST Principal
Aplicación de Web Services Orientadas a Servicios
"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from dotenv import load_dotenv
from .config import settings
from .database import init_db
from .routers import usuarios, productos, pedidos

# Cargar variables de entorno
load_dotenv()

# Crear aplicación FastAPI
app = FastAPI(
    title="TecnoWeb - Plataforma de Crowdfunding Académico",
    description="API para una plataforma donde se comparten y financian proyectos académicos, de investigación e innovación",
    version="1.0.0"
)

# Configurar CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins_list,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Inicializar base de datos
init_db()

# Incluir routers
app.include_router(usuarios.router)
app.include_router(productos.router)
app.include_router(pedidos.router)


@app.get("/")
def read_root():
    """Endpoint raíz de la API"""
    return {
        "mensaje": "Bienvenido a TecnoWeb - Plataforma de Crowdfunding Académico",
        "versión": "1.0.0",
        "descripcion": "Plataforma para compartir y financiar proyectos académicos, de investigación e innovación",
        "documentación": "/docs",
        "endpoints_principales": {
            "usuarios": "/api/v1/usuarios",
            "proyectos": "/api/v1/proyectos",
            "donaciones": "/api/v1/donaciones"
        }
    }


@app.get("/health")
def health_check():
    """Verificar estado de la API"""
    return {
        "status": "healthy",
        "message": "API funcionando correctamente"
    }


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        app,
        host=os.getenv("HOST", "0.0.0.0"),
        port=int(os.getenv("PORT", 8000)),
        reload=os.getenv("DEBUG", True)
    )
