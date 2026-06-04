from sqlalchemy import Column, Integer, String, DateTime, ForeignKey, Table
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from app.database import Base

tarea_etiqueta = Table(
    "tarea_etiquetas",
    Base.metadata,
    Column("tarea_id", Integer, ForeignKey("tareas.id")),
    Column("etiqueta_id", Integer, ForeignKey("etiquetas.id"))
)

class Tarea(Base):
    __tablename__ = "tareas"

    id = Column(Integer, primary_key=True, index=True)
    titulo = Column(String(200), nullable=False)
    descripcion = Column(String(1000))
    estado = Column(String(50), default="pendiente")  # pendiente, en_progreso, completada
    prioridad = Column(String(50), default="media")  # baja, media, alta
    fecha_creacion = Column(DateTime(timezone=True), server_default=func.now())
    fecha_limite = Column(DateTime(timezone=True), nullable=True)
    sprint_id = Column(Integer, ForeignKey("sprints.id"), nullable=False)
    responsable_id = Column(Integer, ForeignKey("usuarios.id"), nullable=True)

    sprint = relationship("Sprint", back_populates="tareas")
    responsable = relationship("Usuario", back_populates="tareas")
    comentarios = relationship("Comentario", back_populates="tarea")
    etiquetas = relationship("Etiqueta", secondary=tarea_etiqueta, back_populates="tareas")