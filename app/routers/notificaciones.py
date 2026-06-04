from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.notificacion import Notificacion
from app.schemas.notificacion import NotificacionCreate, NotificacionUpdate, NotificacionResponse
from app.auth.dependencies import get_current_user
from app.models.usuario import Usuario
from typing import List

router = APIRouter(prefix="/notificaciones", tags=["Notificaciones"])

@router.get("/", response_model=List[NotificacionResponse])
def listar_notificaciones(skip: int = 0, limit: int = 100, db: Session = Depends(get_db), current_user: Usuario = Depends(get_current_user)):
    return db.query(Notificacion).filter(Notificacion.usuario_id == current_user.id).offset(skip).limit(limit).all()

@router.post("/", response_model=NotificacionResponse, status_code=201)
def crear_notificacion(notificacion: NotificacionCreate, db: Session = Depends(get_db), current_user: Usuario = Depends(get_current_user)):
    nuevo = Notificacion(**notificacion.model_dump())
    db.add(nuevo)
    db.commit()
    db.refresh(nuevo)
    return nuevo

@router.get("/{id}", response_model=NotificacionResponse)
def obtener_notificacion(id: int, db: Session = Depends(get_db), current_user: Usuario = Depends(get_current_user)):
    notificacion = db.query(Notificacion).filter(Notificacion.id == id).first()
    if not notificacion:
        raise HTTPException(status_code=404, detail="Notificación no encontrada")
    return notificacion

@router.put("/{id}", response_model=NotificacionResponse)
def actualizar_notificacion(id: int, datos: NotificacionUpdate, db: Session = Depends(get_db), current_user: Usuario = Depends(get_current_user)):
    notificacion = db.query(Notificacion).filter(Notificacion.id == id).first()
    if not notificacion:
        raise HTTPException(status_code=404, detail="Notificación no encontrada")
    for key, value in datos.model_dump(exclude_unset=True).items():
        setattr(notificacion, key, value)
    db.commit()
    db.refresh(notificacion)
    return notificacion

@router.delete("/{id}", status_code=204)
def eliminar_notificacion(id: int, db: Session = Depends(get_db), current_user: Usuario = Depends(get_current_user)):
    notificacion = db.query(Notificacion).filter(Notificacion.id == id).first()
    if not notificacion:
        raise HTTPException(status_code=404, detail="Notificación no encontrada")
    db.delete(notificacion)
    db.commit()