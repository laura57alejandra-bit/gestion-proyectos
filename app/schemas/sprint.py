from pydantic import BaseModel
from datetime import datetime
from typing import Optional

class SprintCreate(BaseModel):
    nombre: str
    objetivo: Optional[str] = None
    estado: Optional[str] = "planificado"
    fecha_inicio: Optional[datetime] = None
    fecha_fin: Optional[datetime] = None
    proyecto_id: int

class SprintUpdate(BaseModel):
    nombre: Optional[str] = None
    objetivo: Optional[str] = None
    estado: Optional[str] = None
    fecha_inicio: Optional[datetime] = None
    fecha_fin: Optional[datetime] = None

class SprintResponse(BaseModel):
    id: int
    nombre: str
    objetivo: Optional[str]
    estado: str
    fecha_inicio: Optional[datetime]
    fecha_fin: Optional[datetime]
    proyecto_id: int

    class Config:
        from_attributes = True