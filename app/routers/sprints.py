from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.sprint import Sprint
from app.schemas.sprint import SprintCreate, SprintUpdate, SprintResponse
from app.auth.dependencies import get_current_user
from app.models.usuario import Usuario
from typing import List

router = APIRouter(prefix="/sprints", tags=["Sprints"])

@router.get("/", response_model=List[SprintResponse])
def listar_sprints(skip: int = 0, limit: int = 100, db: Session = Depends(get_db), current_user: Usuario = Depends(get_current_user)):
    return db.query(Sprint).offset(skip).limit(limit).all()

@router.post("/", response_model=SprintResponse, status_code=201)
def crear_sprint(sprint: SprintCreate, db: Session = Depends(get_db), current_user: Usuario = Depends(get_current_user)):
    nuevo = Sprint(**sprint.model_dump())
    db.add(nuevo)
    db.commit()
    db.refresh(nuevo)
    return nuevo

@router.get("/{id}", response_model=SprintResponse)
def obtener_sprint(id: int, db: Session = Depends(get_db), current_user: Usuario = Depends(get_current_user)):
    sprint = db.query(Sprint).filter(Sprint.id == id).first()
    if not sprint:
        raise HTTPException(status_code=404, detail="Sprint no encontrado")
    return sprint

@router.put("/{id}", response_model=SprintResponse)
def actualizar_sprint(id: int, datos: SprintUpdate, db: Session = Depends(get_db), current_user: Usuario = Depends(get_current_user)):
    sprint = db.query(Sprint).filter(Sprint.id == id).first()
    if not sprint:
        raise HTTPException(status_code=404, detail="Sprint no encontrado")
    for key, value in datos.model_dump(exclude_unset=True).items():
        setattr(sprint, key, value)
    db.commit()
    db.refresh(sprint)
    return sprint

@router.delete("/{id}", status_code=204)
def eliminar_sprint(id: int, db: Session = Depends(get_db), current_user: Usuario = Depends(get_current_user)):
    sprint = db.query(Sprint).filter(Sprint.id == id).first()
    if not sprint:
        raise HTTPException(status_code=404, detail="Sprint no encontrado")
    db.delete(sprint)
    db.commit()