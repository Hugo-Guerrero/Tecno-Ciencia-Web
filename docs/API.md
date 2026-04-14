# Documentación API REST

## Base URL
```
http://localhost:8000
```

## Endpoints Base

### Health Check
```http
GET /health
```

Respuesta:
```json
{
    "status": "healthy",
    "message": "API funcionando correctamente"
}
```

## Usuarios

### Listar Usuarios
```http
GET /api/v1/usuarios
```

**Respuesta:** Array de objetos Usuario

### Crear Usuario
```http
POST /api/v1/usuarios
Content-Type: application/json

{
    "nombre": "Juan Pérez",
    "email": "juan@example.com",
    "contraseña": "tu_contraseña"
}
```

**Respuesta (201 Created):**
```json
{
    "id": 1,
    "nombre": "Juan Pérez",
    "email": "juan@example.com",
    "activo": true,
    "fecha_creacion": "2024-04-06T12:00:00",
    "fecha_actualizacion": "2024-04-06T12:00:00"
}
```

### Obtener Usuario
```http
GET /api/v1/usuarios/{id}
```

### Actualizar Usuario
```http
PUT /api/v1/usuarios/{id}
Content-Type: application/json

{
    "nombre": "Juan Pedro Pérez",
    "email": "juanpedro@example.com"
}
```

### Eliminar Usuario
```http
DELETE /api/v1/usuarios/{id}
```

## Productos

### Listar Productos
```http
GET /api/v1/productos
```

### Crear Producto
```http
POST /api/v1/productos
Content-Type: application/json

{
    "nombre": "Laptop HP",
    "descripcion": "Laptop HP 15 pulgadas",
    "precio": 80000000,
    "stock": 5
}
```

**Nota:** El precio está en centavos (80000000 = $800,000)

### Obtener Producto
```http
GET /api/v1/productos/{id}
```

### Actualizar Producto
```http
PUT /api/v1/productos/{id}
Content-Type: application/json

{
    "precio": 75000000,
    "stock": 10
}
```

### Eliminar Producto
```http
DELETE /api/v1/productos/{id}
```

## Pedidos

### Listar Pedidos
```http
GET /api/v1/pedidos
```

### Crear Pedido
```http
POST /api/v1/pedidos
Content-Type: application/json

{
    "usuario_id": 1,
    "total": 82500000
}
```

### Obtener Pedido
```http
GET /api/v1/pedidos/{id}
```

### Actualizar Pedido
```http
PUT /api/v1/pedidos/{id}
Content-Type: application/json

{
    "estado": "completado",
    "total": 82500000
}
```

**Estados válidos:** pendiente, procesando, completado, cancelado

### Eliminar Pedido
```http
DELETE /api/v1/pedidos/{id}
```

## Esquemas de Datos

### Usuario
```json
{
    "id": 1,
    "nombre": "string",
    "email": "string (email)",
    "activo": boolean,
    "fecha_creacion": "datetime",
    "fecha_actualizacion": "datetime"
}
```

### Producto
```json
{
    "id": 1,
    "nombre": "string",
    "descripcion": "string",
    "precio": 0,
    "stock": 0,
    "activo": boolean,
    "fecha_creacion": "datetime",
    "fecha_actualizacion": "datetime"
}
```

### Pedido
```json
{
    "id": 1,
    "usuario_id": 1,
    "estado": "string",
    "total": 0,
    "fecha_creacion": "datetime",
    "fecha_actualizacion": "datetime"
}
```

## Códigos de Estado HTTP

| Código | Significado |
|--------|------------|
| 200 | OK - Solicitud exitosa |
| 201 | Created - Recurso creado |
| 204 | No Content - Solicitud exitosa sin respuesta |
| 400 | Bad Request - Solicitud inválida |
| 404 | Not Found - Recurso no encontrado |
| 422 | Unprocessable Entity - Validación fallida |
| 500 | Internal Server Error - Error del servidor |

## Errores Comunes

### 422 Unprocessable Entity
Validación de datos fallida. Respuesta típica:
```json
{
    "detail": [
        {
            "loc": ["body", "email"],
            "msg": "invalid email format",
            "type": "value_error.email"
        }
    ]
}
```

### 404 Not Found
```json
{
    "detail": "Usuario no encontrado"
}
```

## Autenticación

**Nota:** La autenticación no está implementada aún. Todos los endpoints son públicos.

## CORS

Los siguientes orígenes están permitidos:
- http://localhost
- http://localhost:3000
- http://127.0.0.1:3000

## Límites de Tasa

No hay límites implementados aún.

## Ejemplos curl

### Crear usuario
```bash
curl -X POST "http://localhost:8000/api/v1/usuarios" \
  -H "Content-Type: application/json" \
  -d '{
    "nombre": "Juan",
    "email": "juan@example.com",
    "contraseña": "password123"
  }'
```

### Listar productos
```bash
curl -X GET "http://localhost:8000/api/v1/productos"
```

### Actualizar producto
```bash
curl -X PUT "http://localhost:8000/api/v1/productos/1" \
  -H "Content-Type: application/json" \
  -d '{"stock": 20}'
```

---

**Última actualización**: Abril 2026
