from pydantic import BaseModel
from datetime import datetime
from typing import Optional

class ComentarioCreate(BaseModel):
    contenido: str
    tarea_id: int

class ComentarioUpdate(BaseModel):
    contenido: Optional[str] = None

class ComentarioResponse(BaseModel):
    id: int
    contenido: str
    fecha_creacion: datetime
    tarea_id: int
    autor_id: int

    class Config:
        from_attributes = True