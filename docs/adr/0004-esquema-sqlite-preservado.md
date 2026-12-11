# ADR-0004 — Esquema SQLite preservado, sin migración

- Estado: aceptado (2026-12-11)

## Contexto

Ya existe una `gestion_empleados.db` creada por la versión anterior (y
estudiantes podrían tener las suyas). Cambiar nombres de tablas/columnas
rompería esas BDs.

## Decisión

Se conservan nombres de tablas y columnas (`empleado`, `departamento`, …) y
el SQL `CREATE TABLE IF NOT EXISTS` de siempre. No se agregan FKs con
enforcement nuevo en este refactor: exigirían que las entidades padre
existan antes de insertar hijos, cambiando comportamiento visible que la
caracterización fijó (T-001). Si se quieren FKs, es un ticket aparte.

## Consecuencias

- Una BD antigua abre y se usa con el código nuevo sin tocar nada.
- La BD sale de git (`.gitignore`): el archivo local del autor se conserva
  fuera del control de versiones al hacer seguimiento de este ticket.
