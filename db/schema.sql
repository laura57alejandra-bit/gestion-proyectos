-- ============================================
-- SCRIPT DDL - Plataforma de Gestión de Proyectos Colaborativos
-- Universidad Piloto de Colombia | 2025-II
-- ============================================

CREATE TABLE usuarios (
    id SERIAL PRIMARY KEY,
    nombre VARCHAR(100) NOT NULL,
    email VARCHAR(100) UNIQUE NOT NULL,
    hashed_password VARCHAR(255) NOT NULL,
    rol VARCHAR(50) DEFAULT 'colaborador',
    activo BOOLEAN DEFAULT TRUE,
    fecha_creacion TIMESTAMPTZ DEFAULT NOW()
);

CREATE TABLE equipos (
    id SERIAL PRIMARY KEY,
    nombre VARCHAR(100) NOT NULL,
    descripcion VARCHAR(500),
    fecha_creacion TIMESTAMPTZ DEFAULT NOW()
);

CREATE TABLE equipo_usuarios (
    id SERIAL PRIMARY KEY,
    equipo_id INTEGER NOT NULL REFERENCES equipos(id),
    usuario_id INTEGER NOT NULL REFERENCES usuarios(id),
    rol_en_equipo VARCHAR(50) DEFAULT 'colaborador',
    fecha_ingreso TIMESTAMPTZ DEFAULT NOW()
);

CREATE TABLE proyectos (
    id SERIAL PRIMARY KEY,
    nombre VARCHAR(100) NOT NULL,
    descripcion VARCHAR(500),
    estado VARCHAR(50) DEFAULT 'activo',
    fecha_inicio TIMESTAMPTZ DEFAULT NOW(),
    fecha_fin TIMESTAMPTZ,
    equipo_id INTEGER NOT NULL REFERENCES equipos(id)
);

CREATE TABLE sprints (
    id SERIAL PRIMARY KEY,
    nombre VARCHAR(100) NOT NULL,
    objetivo VARCHAR(500),
    estado VARCHAR(50) DEFAULT 'planificado',
    fecha_inicio TIMESTAMPTZ,
    fecha_fin TIMESTAMPTZ,
    proyecto_id INTEGER NOT NULL REFERENCES proyectos(id)
);

CREATE TABLE etiquetas (
    id SERIAL PRIMARY KEY,
    nombre VARCHAR(50) UNIQUE NOT NULL,
    color VARCHAR(20) DEFAULT '#000000'
);

CREATE TABLE tareas (
    id SERIAL PRIMARY KEY,
    titulo VARCHAR(200) NOT NULL,
    descripcion VARCHAR(1000),
    estado VARCHAR(50) DEFAULT 'pendiente',
    prioridad VARCHAR(50) DEFAULT 'media',
    fecha_creacion TIMESTAMPTZ DEFAULT NOW(),
    fecha_limite TIMESTAMPTZ,
    sprint_id INTEGER NOT NULL REFERENCES sprints(id),
    responsable_id INTEGER REFERENCES usuarios(id)
);

CREATE TABLE tarea_etiquetas (
    tarea_id INTEGER NOT NULL REFERENCES tareas(id),
    etiqueta_id INTEGER NOT NULL REFERENCES etiquetas(id),
    PRIMARY KEY (tarea_id, etiqueta_id)
);

CREATE TABLE comentarios (
    id SERIAL PRIMARY KEY,
    contenido VARCHAR(1000) NOT NULL,
    fecha_creacion TIMESTAMPTZ DEFAULT NOW(),
    tarea_id INTEGER NOT NULL REFERENCES tareas(id),
    autor_id INTEGER NOT NULL REFERENCES usuarios(id)
);

CREATE TABLE notificaciones (
    id SERIAL PRIMARY KEY,
    mensaje VARCHAR(500) NOT NULL,
    leida BOOLEAN DEFAULT FALSE,
    fecha_creacion TIMESTAMPTZ DEFAULT NOW(),
    usuario_id INTEGER NOT NULL REFERENCES usuarios(id)
);

-- ÍNDICES
CREATE INDEX idx_tareas_estado ON tareas(estado);
CREATE INDEX idx_tareas_sprint ON tareas(sprint_id);
CREATE INDEX idx_notificaciones_usuario ON notificaciones(usuario_id);
CREATE INDEX idx_proyectos_equipo ON proyectos(equipo_id);