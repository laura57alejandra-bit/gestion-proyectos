from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.etiqueta import Etiqueta
from app.schemas.etiqueta import EtiquetaCreate, EtiquetaUpdate, EtiquetaResponse
from app.auth.dependencies import get_current_user
from app.models.usuario import Usuario
from typing import List

router = APIRouter(prefix="/etiquetas", tags=["Etiquetas"])

@router.get("/", response_model=List[EtiquetaResponse])
def listar_etiquetas(skip: int = 0, limit: int = 100, db: Session = Depends(get_db), current_user: Usuario = Depends(get_current_user)):
    return db.query(Etiqueta).offset(skip).limit(limit).all()

@router.post("/", response_model=EtiquetaResponse, status_code=201)
def crear_etiqueta(etiqueta: EtiquetaCreate, db: Session = Depends(get_db), current_user: Usuario = Depends(get_current_user)):
    nuevo = Etiqueta(**etiqueta.model_dump())
    db.add(nuevo)
    db.commit()
    db.refresh(nuevo)
    return nuevo

@router.get("/{id}", response_model=EtiquetaResponse)
def obtener_etiqueta(id: int, db: Session = Depends(get_db), current_user: Usuario = Depends(get_current_user)):
    etiqueta = db.query(Etiqueta).filter(Etiqueta.id == id).first()
    if not etiqueta:
        raise HTTPException(status_code=404, detail="Etiqueta no encontrada")
    return etiqueta

@router.put("/{id}", response_model=EtiquetaResponse)
def actualizar_etiqueta(id: int, datos: EtiquetaUpdate, db: Session = Depends(get_db), current_user: Usuario = Depends(get_current_user)):
    etiqueta = db.query(Etiqueta).filter(Etiqueta.id == id).first()
    if not etiqueta:
        raise HTTPException(status_code=404, detail="Etiqueta no encontrada")
    for key, value in datos.model_dump(exclude_unset=True).items():
        setattr(etiqueta, key, value)
    db.commit()
    db.refresh(etiqueta)
    return etiqueta

@router.delete("/{id}", status_code=204)
def eliminar_etiqueta(id: int, db: Session = Depends(get_db), current_user: Usuario = Depends(get_current_user)):
    etiqueta = db.query(Etiqueta).filter(Etiqueta.id == id).first()
    if not etiqueta:
        raise HTTPException(status_code=404, detail="Etiqueta no encontrada")
    db.delete(etiqueta)
    db.commit()