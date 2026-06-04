from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.comentario import Comentario
from app.schemas.comentario import ComentarioCreate, ComentarioUpdate, ComentarioResponse
from app.auth.dependencies import get_current_user
from app.models.usuario import Usuario
from typing import List

router = APIRouter(prefix="/comentarios", tags=["Comentarios"])

@router.get("/", response_model=List[ComentarioResponse])
def listar_comentarios(skip: int = 0, limit: int = 100, db: Session = Depends(get_db), current_user: Usuario = Depends(get_current_user)):
    return db.query(Comentario).offset(skip).limit(limit).all()

@router.post("/", response_model=ComentarioResponse, status_code=201)
def crear_comentario(comentario: ComentarioCreate, db: Session = Depends(get_db), current_user: Usuario = Depends(get_current_user)):
    nuevo = Comentario(**comentario.model_dump(), autor_id=current_user.id)
    db.add(nuevo)
    db.commit()
    db.refresh(nuevo)
    return nuevo

@router.get("/{id}", response_model=ComentarioResponse)
def obtener_comentario(id: int, db: Session = Depends(get_db), current_user: Usuario = Depends(get_current_user)):
    comentario = db.query(Comentario).filter(Comentario.id == id).first()
    if not comentario:
        raise HTTPException(status_code=404, detail="Comentario no encontrado")
    return comentario

@router.put("/{id}", response_model=ComentarioResponse)
def actualizar_comentario(id: int, datos: ComentarioUpdate, db: Session = Depends(get_db), current_user: Usuario = Depends(get_current_user)):
    comentario = db.query(Comentario).filter(Comentario.id == id).first()
    if not comentario:
        raise HTTPException(status_code=404, detail="Comentario no encontrado")
    for key, value in datos.model_dump(exclude_unset=True).items():
        setattr(comentario, key, value)
    db.commit()
    db.refresh(comentario)
    return comentario

@router.delete("/{id}", status_code=204)
def eliminar_comentario(id: int, db: Session = Depends(get_db), current_user: Usuario = Depends(get_current_user)):
    comentario = db.query(Comentario).filter(Comentario.id == id).first()
    if not comentario:
        raise HTTPException(status_code=404, detail="Comentario no encontrado")
    db.delete(comentario)
    db.commit()