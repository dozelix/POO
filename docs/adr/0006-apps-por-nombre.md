# ADR-0006 — Carpetas por nombre de app, no por evaluación

- Estado: aceptado (2026-12-11, decisión de Samuel). Reemplaza solo la
  estructura de carpetas de ADR-0005; el repo nuevo y la exclusión de
  secretos de ADR-0005 siguen vigentes.

## Contexto

ADR-0005 ordenó el monorepo como `evaluaciones/E2|E3|E4/`. Se prefiere que
cada carpeta se llame como la app que contiene — es como un estudiante busca
un sistema ("la agencia de viajes", "el de empleados") — y que la
correspondencia con la evaluación quede explícita en el README raíz.

## Decisión

| Carpeta (app) | Evaluación |
|---|---|
| `sistema-gestion-empleados/` | E2 |
| `gestion-empleados-indicadores/` | E3 |
| `agencia-de-viajes/` | E4 |

Las tres apps están activas y reciben mantenimiento (ninguna es snapshot).

El README raíz lleva la tabla Evaluación ↔ App como primera referencia.
Cada carpeta conserva su README con su evaluación en el título.

## Consecuencias

- Las rutas de ejecución cambian (`cd sistema-gestion-empleados`), sin
  tocar código: los entry points resuelven sus rutas relativas a su carpeta.
- `evaluaciones/` desaparece; cualquier doc que la mencione es histórica.
