from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.tarea import Tarea
from app.schemas.tarea import TareaCreate, TareaUpdate, TareaResponse
from app.auth.dependencies import get_current_user
from app.models.usuario import Usuario
from typing import List

router = APIRouter(prefix="/tareas", tags=["Tareas"])

@router.get("/", response_model=List[TareaResponse])
def listar_tareas(skip: int = 0, limit: int = 100, db: Session = Depends(get_db), current_user: Usuario = Depends(get_current_user)):
    return db.query(Tarea).offset(skip).limit(limit).all()

@router.post("/", response_model=TareaResponse, status_code=201)
def crear_tarea(tarea: TareaCreate, db: Session = Depends(get_db), current_user: Usuario = Depends(get_current_user)):
    nuevo = Tarea(**tarea.model_dump())
    db.add(nuevo)
    db.commit()
    db.refresh(nuevo)
    return nuevo

@router.get("/{id}", response_model=TareaResponse)
def obtener_tarea(id: int, db: Session = Depends(get_db), current_user: Usuario = Depends(get_current_user)):
    tarea = db.query(Tarea).filter(Tarea.id == id).first()
    if not tarea:
        raise HTTPException(status_code=404, detail="Tarea no encontrada")
    return tarea

@router.put("/{id}", response_model=TareaResponse)
def actualizar_tarea(id: int, datos: TareaUpdate, db: Session = Depends(get_db), current_user: Usuario = Depends(get_current_user)):
    tarea = db.query(Tarea).filter(Tarea.id == id).first()
    if not tarea:
        raise HTTPException(status_code=404, detail="Tarea no encontrada")
    for key, value in datos.model_dump(exclude_unset=True).items():
        setattr(tarea, key, value)
    db.commit()
    db.refresh(tarea)
    return tarea

@router.delete("/{id}", status_code=204)
def eliminar_tarea(id: int, db: Session = Depends(get_db), current_user: Usuario = Depends(get_current_user)):
    tarea = db.query(Tarea).filter(Tarea.id == id).first()
    if not tarea:
        raise HTTPException(status_code=404, detail="Tarea no encontrada")
    db.delete(tarea)
    db.commit()