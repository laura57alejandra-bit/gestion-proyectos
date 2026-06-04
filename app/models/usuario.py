from sqlalchemy import Column, Integer, String, Boolean, DateTime
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from app.database import Base

class Usuario(Base):
    __tablename__ = "usuarios"

    id = Column(Integer, primary_key=True, index=True)
    nombre = Column(String(100), nullable=False)
    email = Column(String(100), unique=True, nullable=False, index=True)
    hashed_password = Column(String(255), nullable=False)
    rol = Column(String(50), default="colaborador")
    activo = Column(Boolean, default=True)
    fecha_creacion = Column(DateTime(timezone=True), server_default=func.now())

    equipos = relationship("EquipoUsuario", back_populates="usuario")
    tareas = relationship("Tarea", back_populates="responsable")
    comentarios = relationship("Comentario", back_populates="autor")
    notificaciones = relationship("Notificacion", back_populates="usuario")