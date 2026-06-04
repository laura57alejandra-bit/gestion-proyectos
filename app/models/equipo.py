from sqlalchemy import Column, Integer, String, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from app.database import Base

class Equipo(Base):
    __tablename__ = "equipos"

    id = Column(Integer, primary_key=True, index=True)
    nombre = Column(String(100), nullable=False)
    descripcion = Column(String(500))
    fecha_creacion = Column(DateTime(timezone=True), server_default=func.now())

    miembros = relationship("EquipoUsuario", back_populates="equipo")
    proyectos = relationship("Proyecto", back_populates="equipo")


class EquipoUsuario(Base):
    __tablename__ = "equipo_usuarios"

    id = Column(Integer, primary_key=True, index=True)
    equipo_id = Column(Integer, ForeignKey("equipos.id"), nullable=False)
    usuario_id = Column(Integer, ForeignKey("usuarios.id"), nullable=False)
    rol_en_equipo = Column(String(50), default="colaborador")
    fecha_ingreso = Column(DateTime(timezone=True), server_default=func.now())

    equipo = relationship("Equipo", back_populates="miembros")
    usuario = relationship("Usuario", back_populates="equipos")