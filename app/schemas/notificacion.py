from pydantic import BaseModel
from datetime import datetime
from typing import Optional

class NotificacionCreate(BaseModel):
    mensaje: str
    usuario_id: int

class NotificacionUpdate(BaseModel):
    leida: Optional[bool] = None

class NotificacionResponse(BaseModel):
    id: int
    mensaje: str
    leida: bool
    fecha_creacion: datetime
    usuario_id: int

    class Config:
        from_attributes = True