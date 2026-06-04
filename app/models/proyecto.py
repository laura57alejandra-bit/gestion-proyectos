from sqlalchemy import Column, Integer, String, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from app.database import Base

class Proyecto(Base):
    __tablename__ = "proyectos"

    id = Column(Integer, primary_key=True, index=True)
    nombre = Column(String(100), nullable=False)
    descripcion = Column(String(500))
    estado = Column(String(50), default="activo")  # activo, pausado, finalizado
    fecha_inicio = Column(DateTime(timezone=True), server_default=func.now())
    fecha_fin = Column(DateTime(timezone=True), nullable=True)
    equipo_id = Column(Integer, ForeignKey("equipos.id"), nullable=False)

    equipo = relationship("Equipo", back_populates="proyectos")
    sprints = relationship("Sprint", back_populates="proyecto")