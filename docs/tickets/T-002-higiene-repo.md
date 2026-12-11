# T-002 — Higiene del repo

- Estado: completado (2026-12-11)
- Historia: Spec, Historia 1
- Seam: `python3 -m py_compile` sobre todo el árbol; arranque de la app

## Objetivo

Dejar el repo en estado limpio para quien clona: sin binarios versionados,
con entry point único y un README que refleje la realidad.

## Alcance

- `app4.py` → `app.py` (el README ya prometía `app.py`)
- `__init__.py` en cada paquete (adiós namespace packages implícitos)
- `.gitignore`: `__pycache__/`, `*.db`, venvs
- Fuera de git: `gestion_empleados.db` y los `__pycache__/*.pyc` versionados
- Borrar `requeriments.txt` (stdlib no instalable, ADR-0003)
- `pyproject.toml` mínimo: nombre, `requires-python`, grupo dev `pytest`
- README reescrito: ejecución, tests, estructura, arquitectura (link a docs)

## Criterios de aceptación

- Given un clon limpio
- When ejecuto `python3 app.py`
- Then abre la ventana y crea la BD; `git status` no muestra binarios

## Fuera de alcance

Renombrar clases o mover carpetas (T-003), corregir bugs (T-004).
