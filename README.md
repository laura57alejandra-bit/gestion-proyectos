# Plataforma de Gestión de Proyectos Colaborativos
**Universidad Piloto de Colombia | Sistemas de Bases de Datos | 2025-II**  
**Docente:** Edicson Pineda Cadena

## Tecnologías
- FastAPI + SQLAlchemy + Alembic
- PostgreSQL 15
- Docker + Docker Compose
- JWT Authentication

## Entidades
1. Usuario
2. Equipo
3. EquipoUsuario
4. Proyecto
5. Sprint
6. Tarea
7. Comentario
8. Etiqueta
9. Notificación

## Instrucciones de despliegue

### Prerrequisitos
- Docker Desktop instalado
- Git instalado

### Pasos

1. Clonar el repositorio
```bash
git clone <url-del-repositorio>
cd gestion-proyectos
```

2. Crear el archivo .env
```bash
cp .env.example .env
```

3. Levantar los contenedores
```bash
docker compose up --build -d
```

4. Ejecutar migraciones
```bash
docker compose exec api alembic upgrade head
```

5. Acceder a la documentación
- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

### Detener los servicios
```bash
docker compose down
```

## Estructura del proyecto
gestion-proyectos/
├── app/
│   ├── main.py
│   ├── database.py
│   ├── models/
│   ├── schemas/
│   ├── routers/
│   ├── services/
│   └── auth/
├── alembic/
├── db/
│   ├── schema.sql
│   └── queries_avanzados.sql
├── docs/
├── tests/
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
└── README.md
## Endpoints principales
- POST /auth/registro
- POST /auth/login
- CRUD /usuarios/
- CRUD /proyectos/
- CRUD /equipos/
- CRUD /sprints/
- CRUD /tareas/
- CRUD /comentarios/
- CRUD /etiquetas/
- CRUD /notificaciones/