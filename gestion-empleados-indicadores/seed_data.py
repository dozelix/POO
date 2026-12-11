"""Datos de demostracion (ficticios) para sembrar la base de datos.

Son credenciales y registros inventados para uso academico local:
`admin` / `admin1234` y compania. Nunca reutilizar en un sistema real.
"""

DEPARTMENTS = ['Tecnología', 'Recursos Humanos', 'Ventas', 'Finanzas']

# (username, clave demo, rol, departamento)
DEMO_EMPLOYEES = [
    ('admin', 'admin1234', 'admin', 'Tecnología'),
    ('beel', '12345678', 'employee', 'Tecnología'),
    ('juan_perez', 'password123', 'employee', 'Ventas'),
    ('maria_garcia', 'password123', 'employee', 'Tecnología'),
    ('carlos_lopez', 'password123', 'employee', 'Tecnología'),
    ('ana_silva', 'password123', 'employee', 'Recursos Humanos'),
    ('luis_diaz', 'password123', 'employee', 'Finanzas'),
    ('sophia_chen', 'password123', 'employee', 'Ventas'),
    ('diego_torres', 'password123', 'employee', 'Tecnología'),
    ('fernando_ruiz', 'password123', 'employee', 'Finanzas'),
]

# (username asignado, titulo, descripcion, fecha limite, estado)
DEMO_PROJECTS = [
    ('beel', 'Desarrollo de API REST', 'Crear API REST para gestión de inventario', '2025-12-31', 'Planning'),
    ('maria_garcia', 'Migración a Cloud', 'Migrar infraestructura a AWS', '2025-11-30', 'Planning'),
    ('carlos_lopez', 'Sistema de Reportes', 'Implementar sistema de reportes avanzados', '2026-01-31', 'Planning'),
    ('diego_torres', 'Actualización de Seguridad', 'Auditoría y mejora de seguridad', '2025-12-15', 'Planning'),
    ('juan_perez', 'App Móvil - Cliente', 'Desarrollar aplicación móvil para cliente', '2026-02-28', 'Planning'),
]
