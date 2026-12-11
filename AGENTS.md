# AGENTS.md — POO (monorepo)

> Normas generales en `~/.config/opencode/AGENTS.md`. Metodología agéntica
> (sin TDD) en `docs/metodologia/metodologia.md`.

## Estructura

- `sistema-gestion-empleados/` — app activa E2 (Empleados, Tkinter+SQLite): su propio
  `AGENTS.md`, README, `docs/` (tickets T-001…T-008, ADRs 0001–0004) y tests.
- `gestion-empleados-indicadores/` — app activa E3 (Empleados+indicadores, MySQL/auth):
  refactorizada en T-009/T-014, tests propios en `tests/`.
- `agencia-de-viajes/` — app activa E4 en equipo (viajes, MySQL):
  refactorizada en T-010…T-013, tests propios en `tests/`.

Cada app es un sistema diferente y autocontenido: dependencias, ejecución
y hasta estilo propios. **Ninguna app comparte código con las demás**:
prohibido importar entre carpetas de apps o crear librerías comunes entre
ellas; si un patrón se repite (p. ej. un tema visual), se duplica a
propósito dentro de cada app. E2 no se toca desde E3/E4 ni viceversa.

## Seguridad

- Nunca versionar `.env` ni `config.json` con credenciales (ver `.gitignore`
  y `docs/adr/0005-monorepo-poo.md`); solo `*.example` con placeholders.
- Si una app necesita config real, se crea local desde su `.example`.

## Comandos

- E2: `cd sistema-gestion-empleados && python3 app.py` · tests: `python3 -m pytest -q`
  desde la raíz (configurado a la suite de E2) o desde `sistema-gestion-empleados/`
  con `~/.venvs/poo-e2/bin/python -m pytest -q`.
- E4: `cd agencia-de-viajes && python3 app.py` (requiere `config.json` local y MySQL) ·
  tests: `~/.venvs/agencia-viajes/bin/python -m pytest tests -q` desde su carpeta.
- E3: `cd gestion-empleados-indicadores && python3 main.py` (requiere `.env` local y MySQL) ·
  tests: `~/.venvs/gestion-indicadores/bin/python -m pytest tests -q` desde su carpeta.
- Commits solo a pedido explícito de Samuel, conventional en español.
