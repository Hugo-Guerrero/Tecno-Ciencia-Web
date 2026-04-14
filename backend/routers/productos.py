"""
Router de Proyectos
"""

from fastapi import APIRouter, HTTPException, Depends, status
from sqlalchemy.orm import Session
from typing import List
from ..schemas import ProyectoCreate, ProyectoUpdate, ProyectoResponse, ProyectoDetailResponse
from ..models import Proyecto
from ..database import get_db

router = APIRouter(
    prefix="/api/v1/proyectos",
    tags=["Proyectos"],
    responses={404: {"description": "Proyecto no encontrado"}}
)


@router.get("/", response_model=List[ProyectoResponse])
async def listar_proyectos(
    skip: int = 0,
    limit: int = 100,
    categoria: str = None,
    estado: str = None,
    activo: bool = True,
    db: Session = Depends(get_db)
):
    """
    Listar todos los proyectos
    
    - **skip**: Número de registros a saltar
    - **limit**: Número máximo de registros
    - **categoria**: Filtrar por categoría (académico, investigación, innovación, etc)
    - **estado**: Filtrar por estado (activo, completado, cancelado)
    - **activo**: Solo proyectos activos
    """
    query = db.query(Proyecto)
    
    if activo is not None:
        query = query.filter(Proyecto.activo == activo)
    
    if categoria:
        query = query.filter(Proyecto.categoria == categoria)
    
    if estado:
        query = query.filter(Proyecto.estado == estado)
    
    proyectos = query.offset(skip).limit(limit).all()
    return proyectos


@router.post("/", response_model=ProyectoResponse, status_code=status.HTTP_201_CREATED)
async def crear_proyecto(
    proyecto: ProyectoCreate,
    creador_id: int,
    db: Session = Depends(get_db)
):
    """
    Crear un nuevo proyecto
    
    - **título**: Título del proyecto
    - **descripción**: Descripción detallada del proyecto
    - **categoría**: académico, investigación, innovación, etc
    - **monto_objetivo**: Monto a recaudar en centavos
    - **creador_id**: ID del usuario creador
    """
    db_proyecto = Proyecto(
        creador_id=creador_id,
        titulo=proyecto.titulo,
        descripcion=proyecto.descripcion,
        categoria=proyecto.categoria,
        monto_objetivo=proyecto.monto_objetivo,
        imagen_url=proyecto.imagen_url,
        url_github=proyecto.url_github,
        url_doc=proyecto.url_doc
    )
    db.add(db_proyecto)
    db.commit()
    db.refresh(db_proyecto)
    
    return db_proyecto


@router.get("/trending", response_model=List[ProyectoResponse])
async def proyectos_trending(
    limit: int = 10,
    db: Session = Depends(get_db)
):
    """Obtener los proyectos con más donantes"""
    proyectos = db.query(Proyecto).filter(
        Proyecto.activo == True
    ).order_by(
        Proyecto.numero_donantes.desc()
    ).limit(limit).all()
    return proyectos


@router.get("/proximos-a-completar", response_model=List[ProyectoResponse])
async def proyectos_proximos(
    limit: int = 10,
    db: Session = Depends(get_db)
):
    """Obtener proyectos próximos a completar su objetivo"""
    # Ordenar por porcentaje de cumplimiento (monto_recaudado / monto_objetivo)
    proyectos = db.query(Proyecto).filter(
        Proyecto.activo == True
    ).all()
    
    # Calcular porcentaje y ordenar
    proyectos_sorted = sorted(
        proyectos,
        key=lambda p: (p.monto_recaudado / p.monto_objetivo if p.monto_objetivo > 0 else 0),
        reverse=True
    )
    
    return proyectos_sorted[:limit]


@router.get("/{proyecto_id}", response_model=ProyectoResponse)
async def obtener_proyecto(
    proyecto_id: int,
    db: Session = Depends(get_db)
):
    """Obtener un proyecto por su ID"""
    proyecto = db.query(Proyecto).filter(Proyecto.id == proyecto_id).first()
    if not proyecto:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Proyecto no encontrado"
        )
    return proyecto


@router.put("/{proyecto_id}", response_model=ProyectoResponse)
async def actualizar_proyecto(
    proyecto_id: int,
    proyecto_update: ProyectoUpdate,
    db: Session = Depends(get_db)
):
    """Actualizar un proyecto"""
    proyecto = db.query(Proyecto).filter(Proyecto.id == proyecto_id).first()
    if not proyecto:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Proyecto no encontrado"
        )
    
    # Actualizar solo los campos proporcionados
    update_data = proyecto_update.dict(exclude_unset=True)
    for campo, valor in update_data.items():
        setattr(proyecto, campo, valor)
    
    db.commit()
    db.refresh(proyecto)
    
    return proyecto


@router.delete("/{proyecto_id}", status_code=status.HTTP_204_NO_CONTENT)
async def eliminar_proyecto(
    proyecto_id: int,
    db: Session = Depends(get_db)
):
    """Eliminar un proyecto"""
    proyecto = db.query(Proyecto).filter(Proyecto.id == proyecto_id).first()
    if not proyecto:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Proyecto no encontrado"
        )
    
    db.delete(proyecto)
    db.commit()
    
    return None
