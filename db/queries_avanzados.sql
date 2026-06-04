-- ============================================
-- CONSULTAS SQL AVANZADAS
-- Plataforma de Gestión de Proyectos Colaborativos
-- Universidad Piloto de Colombia | 2025-II
-- ============================================

-- CONSULTA 1: Tareas por estado y responsable
-- Muestra todas las tareas agrupadas por estado con el nombre del responsable
SELECT 
    t.id,
    t.titulo,
    t.estado,
    t.prioridad,
    t.fecha_limite,
    u.nombre AS responsable,
    s.nombre AS sprint,
    p.nombre AS proyecto
FROM tareas t
LEFT JOIN usuarios u ON t.responsable_id = u.id
JOIN sprints s ON t.sprint_id = s.id
JOIN proyectos p ON s.proyecto_id = p.id
ORDER BY t.estado, t.prioridad DESC;

-- CONSULTA 2: Velocidad de equipo por sprint
-- Cuenta cuántas tareas completadas tiene cada sprint
SELECT 
    p.nombre AS proyecto,
    s.nombre AS sprint,
    s.fecha_inicio,
    s.fecha_fin,
    COUNT(t.id) AS total_tareas,
    SUM(CASE WHEN t.estado = 'completada' THEN 1 ELSE 0 END) AS tareas_completadas,
    SUM(CASE WHEN t.estado = 'pendiente' THEN 1 ELSE 0 END) AS tareas_pendientes,
    ROUND(
        SUM(CASE WHEN t.estado = 'completada' THEN 1 ELSE 0 END) * 100.0 / NULLIF(COUNT(t.id), 0), 2
    ) AS porcentaje_completado
FROM sprints s
JOIN proyectos p ON s.proyecto_id = p.id
LEFT JOIN tareas t ON t.sprint_id = s.id
GROUP BY p.nombre, s.nombre, s.fecha_inicio, s.fecha_fin
ORDER BY porcentaje_completado DESC;

-- CONSULTA 3: Tareas vencidas sin completar
-- Muestra tareas cuya fecha límite ya pasó y no están completadas
SELECT 
    t.id,
    t.titulo,
    t.estado,
    t.fecha_limite,
    u.nombre AS responsable,
    u.email,
    s.nombre AS sprint,
    p.nombre AS proyecto,
    NOW() - t.fecha_limite AS dias_vencida
FROM tareas t
JOIN sprints s ON t.sprint_id = s.id
JOIN proyectos p ON s.proyecto_id = p.id
LEFT JOIN usuarios u ON t.responsable_id = u.id
WHERE t.fecha_limite < NOW() 
AND t.estado != 'completada'
ORDER BY t.fecha_limite ASC;

-- CONSULTA 4: Miembros más activos por proyecto
-- Cuenta comentarios y tareas asignadas por usuario
SELECT 
    u.id,
    u.nombre,
    u.email,
    p.nombre AS proyecto,
    COUNT(DISTINCT t.id) AS tareas_asignadas,
    COUNT(DISTINCT c.id) AS comentarios_realizados,
    COUNT(DISTINCT t.id) + COUNT(DISTINCT c.id) AS actividad_total
FROM usuarios u
JOIN equipo_usuarios eu ON u.id = eu.usuario_id
JOIN proyectos p ON eu.equipo_id = p.equipo_id
LEFT JOIN sprints s ON s.proyecto_id = p.id
LEFT JOIN tareas t ON t.sprint_id = s.id AND t.responsable_id = u.id
LEFT JOIN comentarios c ON c.autor_id = u.id AND c.tarea_id = t.id
GROUP BY u.id, u.nombre, u.email, p.nombre
ORDER BY actividad_total DESC;

-- CONSULTA 5: Resumen general de proyectos
-- Vista general del estado de cada proyecto
SELECT 
    p.id,
    p.nombre AS proyecto,
    p.estado,
    e.nombre AS equipo,
    COUNT(DISTINCT s.id) AS total_sprints,
    COUNT(DISTINCT t.id) AS total_tareas,
    SUM(CASE WHEN t.estado = 'completada' THEN 1 ELSE 0 END) AS tareas_completadas,
    COUNT(DISTINCT eu.usuario_id) AS miembros_equipo
FROM proyectos p
JOIN equipos e ON p.equipo_id = e.id
LEFT JOIN sprints s ON s.proyecto_id = p.id
LEFT JOIN tareas t ON t.sprint_id = s.id
LEFT JOIN equipo_usuarios eu ON eu.equipo_id = e.id
GROUP BY p.id, p.nombre, p.estado, e.nombre
ORDER BY p.id;

-- ============================================
-- VISTAS
-- ============================================

-- VISTA 1: Vista de tareas completa
CREATE OR REPLACE VIEW vista_tareas_detalle AS
SELECT 
    t.id,
    t.titulo,
    t.descripcion,
    t.estado,
    t.prioridad,
    t.fecha_creacion,
    t.fecha_limite,
    u.nombre AS responsable,
    s.nombre AS sprint,
    p.nombre AS proyecto,
    e.nombre AS equipo
FROM tareas t
LEFT JOIN usuarios u ON t.responsable_id = u.id
JOIN sprints s ON t.sprint_id = s.id
JOIN proyectos p ON s.proyecto_id = p.id
JOIN equipos e ON p.equipo_id = e.id;

-- VISTA 2: Vista de notificaciones no leidas por usuario
CREATE OR REPLACE VIEW vista_notificaciones_pendientes AS
SELECT 
    n.id,
    n.mensaje,
    n.fecha_creacion,
    u.nombre AS usuario,
    u.email
FROM notificaciones n
JOIN usuarios u ON n.usuario_id = u.id
WHERE n.leida = FALSE
ORDER BY n.fecha_creacion DESC;

-- ============================================
-- ÍNDICES
-- ============================================

CREATE INDEX IF NOT EXISTS idx_tareas_estado ON tareas(estado);
CREATE INDEX IF NOT EXISTS idx_tareas_sprint ON tareas(sprint_id);
CREATE INDEX IF NOT EXISTS idx_tareas_responsable ON tareas(responsable_id);
CREATE INDEX IF NOT EXISTS idx_notificaciones_usuario ON notificaciones(usuario_id);
CREATE INDEX IF NOT EXISTS idx_proyectos_equipo ON proyectos(equipo_id);