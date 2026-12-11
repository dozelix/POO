# AGENTS.md — POO (monorepo)

> Normas generales en `~/.config/opencode/AGENTS.md`. Metodología agéntica
> (sin TDD) en `docs/metodologia/metodologia.md`.

## Estructura

- `sistema-gestion-empleados/` — app activa (Empleados, Tkinter+SQLite): su propio
  `AGENTS.md`, README, `docs/` (tickets T-001…T-008, ADRs 0001–0004) y tests.
- `gestion-empleados-indicadores/` — snapshot histórico (Empleados+indicadores, MySQL/auth).
- `agencia-de-viajes/` — snapshot histórico en equipo (viajes, MySQL).

Cada evaluación es independiente: dependencias, ejecución y hasta estilo
propios. No se comparte código entre carpetas ni se refactorizan los
snapshots E3/E4 salvo ticket explícito. E2 es la única con desarrollo activo.

## Seguridad

- Nunca versionar `.env` ni `config.json` con credenciales (ver `.gitignore`
  y `docs/adr/0005-monorepo-poo.md`); solo `*.example` con placeholders.
- Si un snapshot necesita config real, se crea local desde su `.example`.

## Comandos

- E2: `cd sistema-gestion-empleados && python3 app.py` · tests: `python3 -m pytest -q`
  desde la raíz (configurado a la suite de E2) o desde `sistema-gestion-empleados/`
  con `~/.venvs/poo-e2/bin/python -m pytest -q`.
- Commits solo a pedido explícito de Samuel, conventional en español.
