# 🚀 TecnoWeb - Plataforma de Crowdfunding Académico

Una plataforma innovadora para compartir, descubrir y financiar proyectos académicos, de investigación e innovación.

## 📋 Descripción del Proyecto

**TecnoWeb** es una plataforma web que conecta investigadores, académicos e innovadores con patrocinadores interesados en financiar proyectos de impacto científico y tecnológico. Los creadores pueden publicar sus proyectos con objetivos de financiamiento, y donadores de todo el mundo pueden contribuir económicamente.

### Objetivos
- ✅ Democratizar el acceso a financiamiento académico
- ✅ Conectar talento con recursos
- ✅ Promover la transparencia en la gestión de fondos
- ✅ Crear comunidad de innovadores y patrocinadores

## ✨ Características Principales

### 👨‍🔬 Para Creadores
- Crear y publicar proyectos académicos de investigación
- Establecer objetivos de financiamiento
- Cargar imágenes y documentación
- Configurar información de cuenta bancaria para recibir donaciones
- Gestionar perfiles públicos
- Rastrear progreso de recaudación en tiempo real

### 💝 Para Donadores
- Explorar proyectos académicos disponibles
- Filtrar por categoría y objetivo de financiamiento
- Realizar donaciones seguras
- Cargar comprobante de pago
- Ver historial de contribuciones
- Acceder a perfiles de creadores

### ⚙️ Para Administradores
- Panel de control completo
- Gestionar todos los usuarios (crear, editar, eliminar)
- Moderar proyectos
- Gestionar donaciones
- Ver estadísticas y reportes
- Configurar parámetros del sistema

## 🛠 Stack Tecnológico

### Backend
- **Framework**: FastAPI (Python 3.14+)
- **ORM**: SQLAlchemy
- **Base de datos**: SQLite (desarrollo)
- **Validación**: Pydantic
- **Servidor**: Uvicorn
- **CORS**: Habilitado para frontend

### Frontend
- **HTML5**: Estructura moderna
- **CSS3**: Diseño responsivo y elegante
- **JavaScript Vanilla**: Lógica sin dependencias externas
- **LocalStorage**: Gestión de sesiones
- **Fetch API**: Comunicación con backend

## 📦 Requisitos Previos

- **Python**: 3.8 o superior
- **pip**: Gestor de paquetes Python
- **Navegador web**: Chrome, Firefox, Edge o Safari (versiones recientes)
- **Sistema**: Windows, Linux o macOS

## 🚀 Guía de Instalación

### 1️⃣ Clonar/Descargar el Proyecto

```bash
cd d:\Proyectos_Programacion\Python\mis_ambientes_py\Tecno
```

### 2️⃣ Crear Entorno Virtual

```bash
# Windows
python -m venv .venv
.\.venv\Scripts\activate

# Linux/Mac
python3 -m venv venv
source venv/bin/activate
```

### 3️⃣ Instalar Dependencias

```bash
pip install -r backend/requirements.txt
```

### 4️⃣ Ejecutar el Proyecto

Necesitarás **dos terminales**:

#### Terminal 1: Ejecutar Backend (API)
```bash
.\.venv\Scripts\uvicorn backend.main:app --reload --host 0.0.0.0 --port 8000
```

Verás:
```
INFO:     Uvicorn running on http://0.0.0.0:8000
INFO:     Application startup complete.
```

#### Terminal 2: Ejecutar Frontend
```bash
.\.venv\Scripts\python -m http.server 3000 -d frontend
```

Verás:
```
Serving HTTP on 0.0.0.0 port 3000...
```

### 5️⃣ Acceder a la Plataforma

Abre tu navegador y ve a:
```
http://localhost:3000
```

## 📂 Estructura del Proyecto

```
Tecno/
├── backend/                          # API REST con FastAPI
│   ├── main.py                      # Punto de entrada de la app
│   ├── config.py                    # Configuración (CORS, URLs, etc)
│   ├── database.py                  # Configuración de BD y sesiones
│   ├── models.py                    # Modelos SQLAlchemy (Usuario, Proyecto, Donación)
│   ├── schemas.py                   # Esquemas Pydantic para validación
│   ├── requirements.txt             # Dependencias del backend
│   └── routers/                     # Endpoints de la API
│       ├── usuarios.py              # CRUD de usuarios
│       ├── productos.py             # CRUD de proyectos
│       └── pedidos.py               # CRUD de donaciones
│
├── frontend/                         # Aplicación web cliente
│   ├── index.html                   # HTML principal con todas las secciones
│   ├── config.js                    # Configuración de API y funciones http
│   ├── script.js                    # Lógica principal (auth, validación, CRUD)
│   └── style.css                    # Estilos CSS responsivos
│
├── database/                         # Configuración de base de datos
│   ├── schema.sql                   # Esquema inicial SQL
│   └── init.sql                     # Datos de prueba
│
├── docs/                             # Documentación
│   ├── API.md                       # Documentación de endpoints
│   └── DEVELOPMENT.md               # Guía de desarrollo
│
├── tests/                            # Tests unitarios
│
├── .env                             # Variables de entorno
├── .gitignore                       # Archivos git ignorados
└── README.md                        # Este archivo
```

## 🔐 Cuentas de Prueba

| Rol | Email | Contraseña | Permiso |
|-----|-------|-----------|---------|
| 👨‍💼 **Admin** | `admin@tecno.com` | `admin123` | ⚙️ Gestionar todo |
| 👨‍🔬 **Creador** | `creador@tecno.com` | `creador123` | 🚀 Crear proyectos |
| 👩‍💼 **Donador** | `donador@tecno.com` | `donador123` | 💝 Donar a proyectos |

### ¿Cómo Probar?
1. Ve a http://localhost:3000
2. Haz clic en **🔐 Login**
3. Ingresa email y contraseña
4. ¡Explora según tu rol! 🎉

## 📡 Endpoints de la API

### Base URL
```
http://localhost:8000
```

### Documentación Interactiva
- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

### Usuarios
```
GET     /api/v1/usuarios              # Listar todos
POST    /api/v1/usuarios              # Crear nuevo
GET     /api/v1/usuarios/{id}         # Obtener por ID
PUT     /api/v1/usuarios/{id}         # Actualizar
DELETE  /api/v1/usuarios/{id}         # Eliminar
```

### Proyectos (Productos)
```
GET     /api/v1/productos             # Listar todos
POST    /api/v1/productos             # Crear nuevo
GET     /api/v1/productos/{id}        # Obtener por ID
PUT     /api/v1/productos/{id}        # Actualizar
DELETE  /api/v1/productos/{id}        # Eliminar
```

### Donaciones (Pedidos)
```
GET     /api/v1/pedidos               # Listar todas
POST    /api/v1/pedidos               # Crear donación
GET     /api/v1/pedidos/{id}          # Obtener por ID
PUT     /api/v1/pedidos/{id}          # Actualizar
DELETE  /api/v1/pedidos/{id}          # Eliminar
```

## 👥 Roles y Permisos

### 1. Administrador (Admin)
**Puede:**
- ✅ Ver todos los usuarios
- ✅ Eliminar usuarios
- ✅ Ver todos los proyectos
- ✅ Eliminar proyectos inapropiados
- ✅ Ver todas las donaciones
- ✅ Eliminar donaciones fraudulentas
- ✅ Acceder al panel de control

**No puede:**
- ❌ Ver información bancaria completa de otros (solo campos públicos)
- ❌ Modificar montos de donaciones

### 2. Creador (Creador de Proyectos)
**Puede:**
- ✅ Ver su perfil
- ✅ Crear proyectos académicos
- ✅ Cargar imagen del proyecto
- ✅ Especificar cuenta bancaria para recibir fondos
- ✅ Ver proyectos disponibles
- ✅ Ver donaciones a sus proyectos
- ✅ Donar a otros proyectos (como donador adicional)

**No puede:**
- ❌ Eliminar proyectos 
- ❌ Ver proyectos privados de otros
- ❌ Acceder al panel de admin

### 3. Donador (Patrocinador)
**Puede:**
- ✅ Ver su perfil
- ✅ Ver todos los proyectos públicos
- ✅ Donar a proyectos
- ✅ Cargar comprobante de donación
- ✅ Rastrear sus contribuciones

**No puede:**
- ❌ Crear proyectos
- ❌ Ver información bancaria completa
- ❌ Acceder al panel de admin

## 🎯 Flujo de Uso

### Flujo: Crear y Financiar un Proyecto

```
1. REGISTRO
   ├─ Creador se registra en el sistema
   └─ Selecciona rol: "Creador"

2. CREAR PROYECTO
   ├─ Ingresa título, descripción, categoría
   ├─ Define meta de financiamiento
   ├─ Carga imagen del proyecto
   ├─ Especifica info bancaria (Transferencia/PayPal)
   └─ Publica el proyecto

3. BÚSQUEDA DE DONADORES
   ├─ Proyecto aparece públicamente
   ├─ Donadores ven en interfaz
   └─ Se comparte en redes

4. DONACIÓN
   ├─ Donador se registra/login
   ├─ Selecciona proyecto
   ├─ Ingresa monto
   ├─ Carga comprobante de pago
   └─ Donación registrada

5. RECAUDACIÓN
   ├─ Proyecto sigue recibiendo donaciones
   ├─ Barra de progreso se actualiza
   └─ Cuando llega a meta → ¡Éxito!

6. PAGO
   ├─ Fondos se transfieren a cuenta del creador
   └─ Donadores reciben comprobante
```

## 🔧 Configuración Avanzada

### Cambiar URL del API
En el navegador, accede a http://localhost:3000 y la URL se guarda automáticamente en `localStorage`.

### Habilitar HTTPS
Edita `backend/config.py` y configura certificados SSL.

### Cambiar Puerto del Backend
```bash
uvicorn backend.main:app --port 9000 --reload
```

### Cambiar Puerto del Frontend
```bash
python -m http.server 4000 -d frontend
```

## 📊 Modelos de Datos

### Usuario
```python
- id (int)
- nombre (str)
- email (str, único)
- contraseña (str) - Nota: Sin encripción en v1 (TODO)
- rol (str: 'admin', 'creador', 'donador')
- institución (str)
- biografía (str)
- tipo_cuenta (str: 'Transferencia', 'PayPal', etc)
- cuenta (str: IBAN, numero_cuenta, email)
- activo (bool)
```

### Proyecto
```python
- id (int)
- titulo (str)
- descripción (str)
- categoría (str)
- monto_objetivo (int, en centavos)
- monto_recaudado (int, en centavos)
- imagen_url (str)
- url_github (str)
- url_documentación (str)
- creador_id (int, FK)
- tipo_cuenta (str)
- cuenta_recepción (str)
- estado (str: 'activo', 'completado', 'cancelado')
- numero_donantes (int)
```

### Donación
```python
- id (int)
- proyecto_id (int, FK)
- donador_id (int, FK)
- monto (int, en centavos)
- mensaje (str)
- comprobante_url (str)
- estado (str: 'pendiente', 'confirmada', 'rechazada')
- fecha_creación (datetime)
```

## 🐛 Solución de Problemas

### Error: "Email o contraseña incorrectos"
- ✅ Recarga la página (Ctrl+F5)
- ✅ Verifica las credenciales exactas
- ✅ Revisa consola del navegador (F12)

### Error: "Cannot GET /"
- ✅ Verifica que `http.server` esté corriendo en puerto 3000
- ✅ Revisa que estés en `d:\Proyectos_Programacion\Python\mis_ambientes_py\Tecno`

### Error: "API unavailable"
- ✅ Verifica que Uvicorn está ejecutándose en puerto 8000
- ✅ Comprueba en http://localhost:8000/docs

### Base de datos vacía
```bash
# Recrear la base de datos
python -c "from backend.main import app; from backend.models import Base; from backend.database import engine; Base.metadata.drop_all(engine); Base.metadata.create_all(engine)"
```

## 📝 Notas de Desarrollo

### Seguridad (TODO en v2)
- [ ] Encriptación de contraseñas con bcrypt
- [ ] JWT tokens para autenticación stateless
- [ ] Validación de CORS más restrictiva
- [ ] Sanitización de entrada de datos
- [ ] Rate limiting en endpoints

### Mejoras Futuras
- [ ] Sistema de notificaciones por email
- [ ] Búsqueda y filtros avanzados
- [ ] Sistema de comentarios en proyectos
- [ ] Integración con pasarelas de pago reales
- [ ] Dashboard de estadísticas
- [ ] Export de reportes

## 📞 Soporte

¿Problemas? Revisa:
1. Este README
2. Archivos en `/docs/`
3. Documentación Swagger: http://localhost:8000/docs
4. Consola del navegador (F12)

## 📄 Licencia

Proyecto desarrollado como ejemplo educativo.

## ✍️ Autores

- **Hugo Emiliano Guerrero Campos**
- **José Enrique Ramírez Guerrero**
- **Emmanuel Yepiz Ramirez**

---

**¡Gracias por usar TecnoWeb!** 🚀

Para empezar ahora mismo, sigue los pasos en la sección **Guía de Instalación**.

## Uso

### Ejecutar el Backend

```bash
cd backend
python main.py
```

O usando uvicorn directamente:
```bash
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

El API estará disponible en:
- URL: http://localhost:8000
- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

### Acceder al Frontend

1. Abre el archivo `frontend/index.html` en tu navegador
2. O sirve los archivos usando un servidor web:
```bash
# Con Python 3
python -m http.server 3000 -d frontend

# Con Node.js (si tienes http-server instalado)
npx http-server frontend -p 3000
```

Luego accede a http://localhost:3000

## API Endpoints (Por implementar)

### Usuarios
- `GET /api/v1/usuarios` - Listar todos los usuarios
- `POST /api/v1/usuarios` - Crear nuevo usuario
- `GET /api/v1/usuarios/{id}` - Obtener usuario por ID
- `PUT /api/v1/usuarios/{id}` - Actualizar usuario
- `DELETE /api/v1/usuarios/{id}` - Eliminar usuario

### Productos
- `GET /api/v1/productos` - Listar todos los productos
- `POST /api/v1/productos` - Crear nuevo producto
- `GET /api/v1/productos/{id}` - Obtener producto por ID
- `PUT /api/v1/productos/{id}` - Actualizar producto
- `DELETE /api/v1/productos/{id}` - Eliminar producto

### Pedidos
- `GET /api/v1/pedidos` - Listar todos los pedidos
- `POST /api/v1/pedidos` - Crear nuevo pedido
- `GET /api/v1/pedidos/{id}` - Obtener pedido por ID
- `PUT /api/v1/pedidos/{id}` - Actualizar pedido
- `DELETE /api/v1/pedidos/{id}` - Eliminar pedido

## Base de Datos

### Inicializar la base de datos (SQLite)
La base de datos SQLite se crea automáticamente. Para precarga datos:

```bash
# SQLite
sqlite3 database.db < database/schema.sql
sqlite3 database.db < database/init.sql
```

### Para PostgreSQL/MySQL
Actualiza la configuración en `.env` y ejecuta:
```bash
# Crea la base de datos en tu servidor
psql -U usuario -h localhost -c "CREATE DATABASE nombre_base_datos;"

# Luego carga el esquema
psql -U usuario -h localhost -d nombre_base_datos < database/schema.sql
psql -U usuario -h localhost -d nombre_base_datos < database/init.sql
```

## Desarrollo

### Crear nuevos routers
1. Crea archivos en `backend/routers/`
2. Importa y incluye en `main.py`

Ejemplo en `backend/routers/usuarios.py`:
```python
from fastapi import APIRouter
from typing import List

router = APIRouter(
    prefix="/api/v1/usuarios",
    tags=["Usuarios"]
)

@router.get("/", response_model=List[UsuarioResponse])
async def listar_usuarios():
    # Implementar
    pass
```

### Ejecutar tests
```bash
pytest tests/ -v
```

## Variables de Entorno

Ver archivo `.env` para todas las configuraciones disponibles.

## Seguridad

⚠️ **IMPORTANTE**: En producción:
- Cambiar `DEBUG = False`
- Generar una nueva `SECRET_KEY`
- Usar HTTPS
- Implementar autenticación y autorización
- Validar y sanitizar entrada de usuarios
- Usar variables de entorno para datos sensibles

## Contribución

Las contribuciones son bienvenidas. Por favor:
1. Fork el proyecto
2. Crea una rama para tu feature (`git checkout -b feature/AmazingFeature`)
3. Commit tus cambios (`git commit -m 'Add some AmazingFeature'`)
4. Push a la rama (`git push origin feature/AmazingFeature`)
5. Abre un Pull Request

## Autores

Hugo Emiliano Guerrero Campos
Jose Enrique Ramirez Guerrero
Emmanuel Yepiz Ramirez
Brayam Rafael García Martínez

## Licencia

Este proyecto está bajo la Licencia MIT. Ver archivo LICENSE para más detalles.

## Soporte

Para reportar bugs o solicitar features, abre un issue en el repositorio.

---

**Última actualización**: Abril 2026
