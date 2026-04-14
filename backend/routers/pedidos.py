"""
Router de Donaciones
"""

from fastapi import APIRouter, HTTPException, Depends, status
from sqlalchemy.orm import Session
from typing import List
from ..schemas import DonacionCreate, DonacionResponse
from ..models import Donacion, Proyecto
from ..database import get_db

router = APIRouter(
    prefix="/api/v1/donaciones",
    tags=["Donaciones"],
    responses={404: {"description": "Donación o Proyecto no encontrado"}}
)


@router.get("/", response_model=List[DonacionResponse])
async def listar_donaciones(
    skip: int = 0,
    limit: int = 100,
    proyecto_id: int = None,
    donador_id: int = None,
    db: Session = Depends(get_db)
):
    """
    Listar todas las donaciones
    
    - **skip**: Número de registros a saltar
    - **limit**: Número máximo de registros
    - **proyecto_id**: Filtrar por proyecto
    - **donador_id**: Filtrar por donador
    """
    query = db.query(Donacion)
    
    if proyecto_id:
        query = query.filter(Donacion.proyecto_id == proyecto_id)
    
    if donador_id:
        query = query.filter(Donacion.donador_id == donador_id)
    
    donaciones = query.offset(skip).limit(limit).all()
    return donaciones


@router.post("/", response_model=DonacionResponse, status_code=status.HTTP_201_CREATED)
async def crear_donacion(
    donacion: DonacionCreate,
    donador_id: int,
    db: Session = Depends(get_db)
):
    """
    Crear una nueva donación (donar a un proyecto)
    
    - **proyecto_id**: ID del proyecto a donar
    - **monto**: Monto a donar en centavos
    - **mensaje**: Mensaje del donador (opcional)
    - **donador_id**: ID del usuario que dona
    """
    # Verificar que el proyecto existe
    proyecto = db.query(Proyecto).filter(Proyecto.id == donacion.proyecto_id).first()
    if not proyecto:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="El proyecto especificado no existe"
        )
    
    # Crear la donación
    db_donacion = Donacion(
        proyecto_id=donacion.proyecto_id,
        donador_id=donador_id,
        monto=donacion.monto,
        mensaje=donacion.mensaje,
        estado="completado"
    )
    
    # Actualizar el proyecto
    proyecto.monto_recaudado += donacion.monto
    proyecto.numero_donantes += 1
    
    # Si se alcanzó el objetivo, cambiar estado
    if proyecto.monto_recaudado >= proyecto.monto_objetivo:
        proyecto.estado = "completado"
    
    db.add(db_donacion)
    db.commit()
    db.refresh(db_donacion)
    
    return db_donacion


@router.get("/proyecto/{proyecto_id}", response_model=List[DonacionResponse])
async def obtener_donaciones_proyecto(
    proyecto_id: int,
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db)
):
    """Obtener todas las donaciones de un proyecto"""
    # Verificar que el proyecto existe
    proyecto = db.query(Proyecto).filter(Proyecto.id == proyecto_id).first()
    if not proyecto:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Proyecto no encontrado"
        )
    
    donaciones = db.query(Donacion).filter(
        Donacion.proyecto_id == proyecto_id
    ).offset(skip).limit(limit).all()
    
    return donaciones


@router.get("/{donacion_id}", response_model=DonacionResponse)
async def obtener_donacion(
    donacion_id: int,
    db: Session = Depends(get_db)
):
    """Obtener una donación por su ID"""
    donacion = db.query(Donacion).filter(Donacion.id == donacion_id).first()
    if not donacion:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Donación no encontrada"
        )
    return donacion


@router.delete("/{donacion_id}", status_code=status.HTTP_204_NO_CONTENT)
async def eliminar_donacion(
    donacion_id: int,
    db: Session = Depends(get_db)
):
    """Cancelar una donación (solo si está pendiente)"""
    donacion = db.query(Donacion).filter(Donacion.id == donacion_id).first()
    if not donacion:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Donación no encontrada"
        )
    
    if donacion.estado != "pendiente":
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Solo se pueden cancelar donaciones pendientes"
        )
    
    # Revertir los cambios en el proyecto
    proyecto = db.query(Proyecto).filter(Proyecto.id == donacion.proyecto_id).first()
    if proyecto:
        proyecto.monto_recaudado -= donacion.monto
        proyecto.numero_donantes -= 1
        proyecto.estado = "activo"  # Si se revertía a completado, volver a activo
    
    db.delete(donacion)
    db.commit()
    
    return None
