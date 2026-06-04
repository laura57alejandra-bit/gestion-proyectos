from sqlalchemy import Column, Integer, String, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from app.database import Base

class Sprint(Base):
    __tablename__ = "sprints"

    id = Column(Integer, primary_key=True, index=True)
    nombre = Column(String(100), nullable=False)
    objetivo = Column(String(500))
    estado = Column(String(50), default="planificado")  # planificado, activo, completado
    fecha_inicio = Column(DateTime(timezone=True), nullable=True)
    fecha_fin = Column(DateTime(timezone=True), nullable=True)
    proyecto_id = Column(Integer, ForeignKey("proyectos.id"), nullable=False)

    proyecto = relationship("Proyecto", back_populates="sprints")
    tareas = relationship("Tarea", back_populates="sprint")