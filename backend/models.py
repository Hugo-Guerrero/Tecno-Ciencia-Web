"""
Modelos de base de datos
"""

from sqlalchemy import Column, Integer, String, DateTime, Boolean, Text, Float
from sqlalchemy.ext.declarative import declarative_base
from datetime import datetime

Base = declarative_base()


class Usuario(Base):
    """Modelo de Usuario - Creador de proyectos o Donador"""
    __tablename__ = "usuarios"
    
    id = Column(Integer, primary_key=True, index=True)
    nombre = Column(String(100), nullable=False)
    email = Column(String(100), unique=True, index=True, nullable=False)
    contraseña = Column(String(255), nullable=False)
    rol = Column(String(50), default="donador")  # donador, creador, admin
    institucion = Column(String(200))  # Para académicos
    bio = Column(Text)
    tipo_cuenta = Column(String(100))  # bancaria, paypal, transferencia
    cuenta = Column(String(500))  # IBAN, cuenta bancaria, email PayPal, etc
    activo = Column(Boolean, default=True)
    fecha_creacion = Column(DateTime, default=datetime.utcnow)
    fecha_actualizacion = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)


class Proyecto(Base):
    """Modelo de Proyecto - Lo que se publica para recibir donaciones"""
    __tablename__ = "proyectos"
    
    id = Column(Integer, primary_key=True, index=True)
    creador_id = Column(Integer, nullable=False, index=True)  # ID del usuario que crea
    titulo = Column(String(200), nullable=False)
    descripcion = Column(Text, nullable=False)
    categoria = Column(String(100), nullable=False)  # académico, investigación, innovación, etc
    monto_objetivo = Column(Integer, nullable=False)  # En centavos
    monto_recaudado = Column(Integer, default=0)  # En centavos
    estado = Column(String(50), default="activo")  # activo, completado, cancelado
    imagen_url = Column(String(500))
    url_github = Column(String(500))
    url_doc = Column(String(500))
    numero_donantes = Column(Integer, default=0)
    tipo_cuenta = Column(String(100))  # bancaria, paypal, transferencia
    cuenta_recepcion = Column(String(500))  # Cuenta para recibir donaciones
    activo = Column(Boolean, default=True)
    fecha_creacion = Column(DateTime, default=datetime.utcnow)
    fecha_actualizacion = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)


class Donacion(Base):
    """Modelo de Donación - Dinero que se dona a un proyecto"""
    __tablename__ = "donaciones"
    
    id = Column(Integer, primary_key=True, index=True)
    proyecto_id = Column(Integer, nullable=False, index=True)
    donador_id = Column(Integer, nullable=False, index=True)
    monto = Column(Integer, nullable=False)  # En centavos
    mensaje = Column(Text)  # Mensaje del donador
    comprobante_url = Column(String(500))  # URL del comprobante de pago
    estado = Column(String(50), default="completado")  # pendiente, completado, rechazado
    fecha_creacion = Column(DateTime, default=datetime.utcnow)
