from pydantic import BaseModel
from datetime import datetime
from typing import Optional

class EquipoCreate(BaseModel):
    nombre: str
    descripcion: Optional[str] = None

class EquipoUpdate(BaseModel):
    nombre: Optional[str] = None
    descripcion: Optional[str] = None

class EquipoResponse(BaseModel):
    id: int
    nombre: str
    descripcion: Optional[str]
    fecha_creacion: datetime

    class Config:
        from_attributes = True

class EquipoUsuarioCreate(BaseModel):
    equipo_id: int
    usuario_id: int
    rol_en_equipo: Optional[str] = "colaborador"

class EquipoUsuarioResponse(BaseModel):
    id: int
    equipo_id: int
    usuario_id: int
    rol_en_equipo: str
    fecha_ingreso: datetime

    class Config:
        from_attributes = True