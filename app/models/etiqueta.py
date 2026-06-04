from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import relationship
from app.database import Base
from app.models.tarea import tarea_etiqueta

class Etiqueta(Base):
    __tablename__ = "etiquetas"

    id = Column(Integer, primary_key=True, index=True)
    nombre = Column(String(50), nullable=False, unique=True)
    color = Column(String(20), default="#000000")

    tareas = relationship("Tarea", secondary=tarea_etiqueta, back_populates="etiquetas")