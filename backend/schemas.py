"""
Esquemas Pydantic para validación
"""

from pydantic import BaseModel, EmailStr
from typing import Optional
from datetime import datetime


class UsuarioBase(BaseModel):
    """Esquema base de Usuario"""
    nombre: str
    email: EmailStr
    rol: str = "donador"


class UsuarioCreate(UsuarioBase):
    """Esquema para crear Usuario"""
    contraseña: str
    tipo_cuenta: Optional[str] = None  # bancaria, paypal, transferencia
    cuenta: Optional[str] = None  # IBAN, cuenta bancaria, email PayPal


class UsuarioUpdate(BaseModel):
    """Esquema para actualizar Usuario"""
    nombre: Optional[str] = None
    email: Optional[EmailStr] = None
    bio: Optional[str] = None
    institucion: Optional[str] = None
    tipo_cuenta: Optional[str] = None
    cuenta: Optional[str] = None


class UsuarioResponse(UsuarioBase):
    """Esquema de respuesta de Usuario"""
    id: int
    contraseña: str  # Incluido para autenticación en frontend
    bio: Optional[str]
    institucion: Optional[str]
    tipo_cuenta: Optional[str]
    cuenta: Optional[str]
    activo: bool
    fecha_creacion: datetime
    fecha_actualizacion: datetime
    
    class Config:
        from_attributes = True


class ProyectoBase(BaseModel):
    """Esquema base de Proyecto"""
    titulo: str
    descripcion: str
    categoria: str
    monto_objetivo: int


class ProyectoCreate(ProyectoBase):
    """Esquema para crear Proyecto"""
    imagen_url: Optional[str] = None
    url_github: Optional[str] = None
    url_doc: Optional[str] = None
    tipo_cuenta: Optional[str] = None  # bancaria, paypal, transferencia
    cuenta_recepcion: Optional[str] = None  # Cuenta para recibir donaciones


class ProyectoUpdate(BaseModel):
    """Esquema para actualizar Proyecto"""
    titulo: Optional[str] = None
    descripcion: Optional[str] = None
    categoria: Optional[str] = None
    monto_objetivo: Optional[int] = None
    estado: Optional[str] = None
    imagen_url: Optional[str] = None
    tipo_cuenta: Optional[str] = None
    cuenta_recepcion: Optional[str] = None


class ProyectoResponse(ProyectoBase):
    """Esquema de respuesta de Proyecto"""
    id: int
    creador_id: int
    monto_recaudado: int
    numero_donantes: int
    estado: str
    imagen_url: Optional[str]
    url_github: Optional[str]
    url_doc: Optional[str]
    tipo_cuenta: Optional[str]
    cuenta_recepcion: Optional[str]
    activo: bool
    fecha_creacion: datetime
    fecha_actualizacion: datetime
    
    class Config:
        from_attributes = True


class DonacionBase(BaseModel):
    """Esquema base de Donación"""
    proyecto_id: int
    monto: int
    mensaje: Optional[str] = None


class DonacionCreate(DonacionBase):
    """Esquema para crear Donación"""
    comprobante_url: Optional[str] = None


class DonacionResponse(BaseModel):
    """Esquema de respuesta de Donación"""
    id: int
    proyecto_id: int
    donador_id: int
    monto: int
    mensaje: Optional[str]
    comprobante_url: Optional[str]
    estado: str
    fecha_creacion: datetime
    
    class Config:
        from_attributes = True


class ProyectoDetailResponse(ProyectoResponse):
    """Esquema detallado del Proyecto con info adicional"""
    progreso_porcentaje: float
    
    @classmethod
    def from_orm(cls, obj):
        # Calcular porcentaje de progreso
        if obj.monto_objetivo > 0:
            progreso = (obj.monto_recaudado / obj.monto_objetivo) * 100
        else:
            progreso = 0
        
        resultado = super().from_orm(obj)
        resultado.progreso_porcentaje = progreso
        return resultado
