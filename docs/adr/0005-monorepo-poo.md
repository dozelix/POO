# ADR-0005 — Monorepo POO con las evaluaciones E2, E3 y E4

- Estado: aceptado (2026-12-11, decisión de Samuel). La estructura de
  carpetas `evaluaciones/E*` fue reemplazada por ADR-0006 (carpetas por
  nombre de app); el resto sigue vigente.
- Nota posterior (2026-12-11): las tres apps están **activas** y reciben
  mantenimiento; donde este ADR dice «snapshot» describe el estado al
  consolidar y ya no aplica (ver T-009…T-014).

## Contexto

La asignatura vivía en tres repos públicos separados (`dozelix/POO-E2`,
`POO-E3`, `POO-E4`) con tres sistemas distintos: empleados+SQLite (E2),
empleados+indicadores+MySQL+auth (E3) y destinos/reservas de viaje (E4).
Esto fragmentaba el material de consulta para estudiantes.

## Decisión

- Un solo repo nuevo `dozelix/POO` (no se renombra `POO-E2`; los originales
  quedan como archivo histórico).
- Estructura simétrica `evaluaciones/E2|E3|E4/`, cada una ejecutable desde
  su carpeta. E2 conserva su refactor, tests y docs; E3/E4 son snapshots
  fieles (origen y commit anotados en su README), sin historial git propio.
- **Secretos fuera**: el `.env` de E3 y el `config.json` de E4 no se copian;
  quedan `.env.example`/`config.example.json` con placeholders, y la
  configuración real está en `.gitignore`. Las credenciales publicadas en
  los repos originales deben rotarse en origen (passwords MySQL, API key).
- La metodología agéntica pasa a la raíz (`docs/metodologia/`); los ADRs y
  tickets históricos de E2 quedan dentro de `evaluaciones/E2/docs/`.

## Consecuencias

- Un único repo que consultar: la raíz indexa las tres evaluaciones.
- E2 deja de correr desde la raíz del repo: se ejecuta desde su carpeta.
- Los snapshots no reciben mantenimiento; cualquier evolución sería un
  ticket nuevo sobre E2 (la app activa), no sobre E3/E4.
