# Guía de Desarrollo

## Estructura del Proyecto

```
Tecno/
├── backend/                    # API REST con FastAPI
│   ├── main.py                 # Punto de entrada principal
│   ├── config.py               # Configuración de la aplicación
│   ├── models.py               # Modelos SQLAlchemy
│   ├── schemas.py              # Esquemas Pydantic
│   ├── requirements.txt        # Dependencias Python
│   ├── routers/                # Rutas de la API
│   │   ├── __init__.py
│   │   ├── usuarios.py         # Endpoints de usuarios
│   │   ├── productos.py        # Endpoints de productos
│   │   └── pedidos.py          # Endpoints de pedidos
│   └── database.py             # Configuración de BD (a crear)
│
├── frontend/                   # Aplicación web cliente
│   ├── index.html              # HTML principal
│   ├── style.css               # Estilos CSS
│   ├── script.js               # Lógica JavaScript
│   └── config.js               # Configuración del cliente
│
├── database/                   # Configuración de BD
│   ├── schema.sql              # Esquema de tablas
│   └── init.sql                # Datos iniciales
│
├── tests/                      # Tests unitarios
│   ├── __init__.py
│   ├── test_main.py
│   ├── test_usuarios.py        # Tests de usuarios
│   ├── test_productos.py       # Tests de productos
│   └── test_pedidos.py         # Tests de pedidos
│
├── docs/                       # Documentación
│   ├── API.md                  # Documentación del API
│   └── DEVELOPMENT.md          # Guía de desarrollo
│
├── .vscode/                    # Configuración de VS Code
│   ├── settings.json           # Configuración del editor
│   ├── tasks.json              # Tareas personalizadas
│   ├── launch.json             # Configuración de debugging
│   └── extensions.json         # Extensiones recomendadas
│
├── .env                        # Variables de entorno
├── .gitignore                  # Archivos ignorados por git
├── README.md                   # Documentación principal
└── requirements.txt            # Dependencias del proyecto
```

## Configuración Inicial

### 1. Entorno Virtual
El entorno virtual ya está configurado en `.venv/`

Para activarlo:
```bash
# Windows
.venv\Scripts\activate

# Linux/Mac
source .venv/bin/activate
```

### 2. Variables de Entorno
Edita `.env` con tus configuraciones:
```env
DEBUG=True
HOST=0.0.0.0
PORT=8000
DATABASE_URL=sqlite:///./database.db
```

### 3. Dependencias
Todas las dependencias están instaladas. Para actualizar:
```bash
pip install -r backend/requirements.txt
```

## Iniciando el Desarrollo

### Ejecutar el Backend

Opción 1: Usar la tarea de VS Code
- Presiona `Ctrl+Shift+B` y selecciona "Ejecutar API Backend"

Opción 2: Desde la terminal
```bash
python backend/main.py
```

Opción 3: Usar uvicorn directamente
```bash
uvicorn backend.main:app --reload --host 0.0.0.0 --port 8000
```

El API estará disponible en: http://localhost:8000

### Acceder a la Documentación del API

- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

### Servir el Frontend

Opción 1: Usar la tarea de VS Code
- Abre la paleta de comandos: `Ctrl+Shift+P`
- Busca: "Ejecutar tarea"
- Selecciona: "Servir Frontend"

Opción 2: Desde la terminal
```bash
python -m http.server 3000 -d frontend
```

Luego accede a: http://localhost:3000

## Debugging

### Con VS Code
1. Ve a la pestaña "Run and Debug" (Ctrl+Shift+D)
2. Selecciona "Python: FastAPI"
3. Presiona F5 para iniciar

### Establer Breakpoints
- Haz clic a la izquierda del número de línea para establecer un breakpoint
- El código se pausará cuando se alcance la línea

## Testing

### Ejecutar Tests
```bash
# Todos los tests
pytest tests/ -v

# Tests específicos
pytest tests/test_usuarios.py -v

# Con cobertura
pytest tests/ --cov=backend
```

Desde VS Code:
1. Ve a la pestaña "Run and Debug"
2. Selecciona "Python: Tests"
3. Presiona F5

## Crear nuevos Endpoints

### Paso 1: Crear el router
Crea un archivo en `backend/routers/` por ejemplo `backend/routers/usuarios.py`:

```python
from fastapi import APIRouter, HTTPException
from typing import List
from ..schemas import UsuarioCreate, UsuarioResponse
from ..models import Usuario

router = APIRouter(
    prefix="/api/v1/usuarios",
    tags=["Usuarios"]
)

@router.get("/", response_model=List[UsuarioResponse])
async def listar_usuarios():
    """Listar todos los usuarios"""
    return []  # Implementar

@router.post("/", response_model=UsuarioResponse)
async def crear_usuario(usuario: UsuarioCreate):
    """Crear nuevo usuario"""
    pass  # Implementar

@router.get("/{usuario_id}", response_model=UsuarioResponse)
async def obtener_usuario(usuario_id: int):
    """Obtener usuario por ID"""
    pass  # Implementar
```

### Paso 2: Importar el router en main.py
```python
from backend.routers import usuarios

app.include_router(usuarios.router)
```

## Mejores Prácticas

### Código
- Usar type hints en todas las funciones
- Documentar funciones con docstrings
- Mantener funciones pequeñas y enfocadas
- Seguir PEP 8

### Base de Datos
- Crear índices en campos consultados frecuentemente
- Usar foreign keys para integridad referencial
- Normalizar el esquema

### API
- Usar verbos HTTP correctamente (GET, POST, PUT, DELETE)
- Retornar códigos de estado HTTP apropiados
- Validar entrada con Pydantic
- Documentar endpoints

### Testing
- Escribir tests para cada endpoint
- Usar fixtures para datos de prueba
- Cubrir casos de error
- Mantener tests simples

## Errores Comunes

### "ModuleNotFoundError"
- Asegúrate de estar en el directorio correcto
- Verifica que el entorno virtual esté activado
- Reinstala las dependencias: `pip install -r backend/requirements.txt`

### Puerto en uso
- Cambia el puerto en `.env`
- O cierra el proceso en ese puerto:
  ```bash
  # Windows
  netstat -ano | findstr :8000
  taskkill /PID <PID> /F
  ```

### CORS errors en frontend
- Verifica que CORS esté habilitado en `main.py`
- Asegúrate de que la URL del API sea correcta en `frontend/config.js`

## Recursos Útiles

- [FastAPI Documentation](https://fastapi.tiangolo.com/)
- [SQLAlchemy Documentation](https://docs.sqlalchemy.org/)
- [Pydantic Documentation](https://docs.pydantic.dev/)
- [Python Type Hints](https://docs.python.org/3/library/typing.html)

## Contacto y Ayuda

Para problemas o preguntas:
1. Revisa la documentación en la carpeta `docs/`
2. Consulta los comentarios en el código
3. Crea un issue en el repositorio

---

**Última actualización**: Abril 2026
