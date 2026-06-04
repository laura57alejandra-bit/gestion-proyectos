from pydantic import BaseModel
from datetime import datetime
from typing import Optional

class ProyectoCreate(BaseModel):
    nombre: str
    descripcion: Optional[str] = None
    estado: Optional[str] = "activo"
    equipo_id: int

class ProyectoUpdate(BaseModel):
    nombre: Optional[str] = None
    descripcion: Optional[str] = None
    estado: Optional[str] = None
    fecha_fin: Optional[datetime] = None

class ProyectoResponse(BaseModel):
    id: int
    nombre: str
    descripcion: Optional[str]
    estado: str
    fecha_inicio: datetime
    fecha_fin: Optional[datetime]
    equipo_id: int

    class Config:
        from_attributes = True