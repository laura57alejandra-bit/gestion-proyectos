from pydantic import BaseModel
from datetime import datetime
from typing import Optional, List

class TareaCreate(BaseModel):
    titulo: str
    descripcion: Optional[str] = None
    estado: Optional[str] = "pendiente"
    prioridad: Optional[str] = "media"
    fecha_limite: Optional[datetime] = None
    sprint_id: int
    responsable_id: Optional[int] = None

class TareaUpdate(BaseModel):
    titulo: Optional[str] = None
    descripcion: Optional[str] = None
    estado: Optional[str] = None
    prioridad: Optional[str] = None
    fecha_limite: Optional[datetime] = None
    responsable_id: Optional[int] = None

class TareaResponse(BaseModel):
    id: int
    titulo: str
    descripcion: Optional[str]
    estado: str
    prioridad: str
    fecha_creacion: datetime
    fecha_limite: Optional[datetime]
    sprint_id: int
    responsable_id: Optional[int]

    class Config:
        from_attributes = True