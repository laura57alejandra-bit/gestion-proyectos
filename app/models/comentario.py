from sqlalchemy import Column, Integer, String, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from app.database import Base

class Comentario(Base):
    __tablename__ = "comentarios"

    id = Column(Integer, primary_key=True, index=True)
    contenido = Column(String(1000), nullable=False)
    fecha_creacion = Column(DateTime(timezone=True), server_default=func.now())
    tarea_id = Column(Integer, ForeignKey("tareas.id"), nullable=False)
    autor_id = Column(Integer, ForeignKey("usuarios.id"), nullable=False)

    tarea = relationship("Tarea", back_populates="comentarios")
    autor = relationship("Usuario", back_populates="comentarios")