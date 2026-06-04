from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.equipo import Equipo, EquipoUsuario
from app.schemas.equipo import EquipoCreate, EquipoUpdate, EquipoResponse, EquipoUsuarioCreate, EquipoUsuarioResponse
from app.auth.dependencies import get_current_user
from app.models.usuario import Usuario
from typing import List

router = APIRouter(prefix="/equipos", tags=["Equipos"])

@router.get("/", response_model=List[EquipoResponse])
def listar_equipos(skip: int = 0, limit: int = 100, db: Session = Depends(get_db), current_user: Usuario = Depends(get_current_user)):
    return db.query(Equipo).offset(skip).limit(limit).all()

@router.post("/", response_model=EquipoResponse, status_code=201)
def crear_equipo(equipo: EquipoCreate, db: Session = Depends(get_db), current_user: Usuario = Depends(get_current_user)):
    nuevo = Equipo(**equipo.model_dump())
    db.add(nuevo)
    db.commit()
    db.refresh(nuevo)
    return nuevo

@router.get("/{id}", response_model=EquipoResponse)
def obtener_equipo(id: int, db: Session = Depends(get_db), current_user: Usuario = Depends(get_current_user)):
    equipo = db.query(Equipo).filter(Equipo.id == id).first()
    if not equipo:
        raise HTTPException(status_code=404, detail="Equipo no encontrado")
    return equipo

@router.put("/{id}", response_model=EquipoResponse)
def actualizar_equipo(id: int, datos: EquipoUpdate, db: Session = Depends(get_db), current_user: Usuario = Depends(get_current_user)):
    equipo = db.query(Equipo).filter(Equipo.id == id).first()
    if not equipo:
        raise HTTPException(status_code=404, detail="Equipo no encontrado")
    for key, value in datos.model_dump(exclude_unset=True).items():
        setattr(equipo, key, value)
    db.commit()
    db.refresh(equipo)
    return equipo

@router.delete("/{id}", status_code=204)
def eliminar_equipo(id: int, db: Session = Depends(get_db), current_user: Usuario = Depends(get_current_user)):
    equipo = db.query(Equipo).filter(Equipo.id == id).first()
    if not equipo:
        raise HTTPException(status_code=404, detail="Equipo no encontrado")
    db.delete(equipo)
    db.commit()

@router.post("/miembros", response_model=EquipoUsuarioResponse, status_code=201)
def agregar_miembro(datos: EquipoUsuarioCreate, db: Session = Depends(get_db), current_user: Usuario = Depends(get_current_user)):
    nuevo = EquipoUsuario(**datos.model_dump())
    db.add(nuevo)
    db.commit()
    db.refresh(nuevo)
    return nuevo