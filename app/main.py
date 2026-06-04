from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routers import auth, usuarios, proyectos, equipos, sprints, tareas, comentarios, etiquetas, notificaciones

app = FastAPI(
    title="Plataforma de Gestión de Proyectos Colaborativos",
    description="""
    ## API Backend - Sistemas de Bases de Datos
    **Universidad Piloto de Colombia | 2025-II**
    ### Endpoints disponibles:
    - **Autenticación**: registro, login
    - **Proyectos**: CRUD completo
    - **Usuarios**: CRUD completo
    - **Equipos**: CRUD completo
    - **Tareas**: CRUD completo
    - **Sprints**: CRUD completo
    - **Comentarios**: CRUD completo
    - **Etiquetas**: CRUD completo
    - **Notificaciones**: CRUD completo
    """,
    version="1.0.0",
    contact={"name": "Grupo 1", "email": "correo@unipiloto.edu.co"},
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth.router)
app.include_router(usuarios.router)
app.include_router(proyectos.router)
app.include_router(equipos.router)
app.include_router(sprints.router)
app.include_router(tareas.router)
app.include_router(comentarios.router)
app.include_router(etiquetas.router)
app.include_router(notificaciones.router)

@app.get("/", tags=["Root"])
def root():
    return {"message": "API Gestión de Proyectos - Universidad Piloto de Colombia"}