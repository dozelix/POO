# AGENTS.md — POO · Evaluación 2

> Normas del proyecto. Las generales viven en `~/.config/opencode/AGENTS.md`.
> Parte del monorepo `POO` (ver `../AGENTS.md`): esta carpeta es la app
> activa. Material académico en español para estudiantes que consultan el repo.

## Stack real

- Python 3.10+ · solo stdlib en runtime (`tkinter`, `sqlite3`)
- Sin dependencias externas en runtime (ver `docs/adr/0003-...`)
- Tests: `pytest`, solo desarrollo, en venv dedicado (nunca pip global, PEP 668):
  `~/.venvs/poo-e2/bin/python -m pytest -q`
- BD: SQLite en `gestion_empleados.db`, se crea sola al arrancar; **no se versiona**

## Metodología

Se aplica **ingeniería de software agéntica**: la misma metodología
(slices verticales, caracterización inicial, tests de aceptación al cerrar
cada slice) ejecutada con agentes — Saulo como principal orquesta y delega
paquetes por ticket a subagentes (`explore`, `general`, `build`, `plan`) o
ejecuta directo. **Sin TDD en este repo** (decisión de Samuel, 2026-12-11).
Detalle en `../docs/metodologia/metodologia.md` (raíz del monorepo).
Regla de oro: **ningún cambio de código sin ticket en `docs/tickets/` y sin seam de test acordado**.

## Estructura (objetivo del refactor)

- `app.py` — entry point (delega en `ui/main_window.py`, el composition root: DB, repositorios, servicios y ventana)
- `domain/` entidades POO · `data/` persistencia SQLite · `services/` lógica
  de negocio y validación · `utilities/` validaciones puras · `ui/` Tkinter
- `tests/` caracterización y regresión

## Gotchas

- Identificadores en **inglés** (PEP8); textos de UI, mensajes y docs en español
- El esquema SQLite conserva nombres de tablas/columnas del código original:
  una BD antigua debe seguir funcionando sin migración (ADR-0004)
- Ejecutar con `python3 app.py` desde esta carpeta (`cd sistema-gestion-empleados` desde la raíz del monorepo); la BD se crea junto a `app.py`, dentro de esta carpeta
- Commits solo a pedido explícito de Samuel, conventional commits en español
