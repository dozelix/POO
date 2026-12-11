# ADR-0003 — Runtime sin dependencias externas; pytest solo en desarrollo

- Estado: aceptado (2026-12-11)

## Contexto

El `requeriments.txt` original listaba `sqlite` y `tkinter`, que son stdlib
y no instalables por pip. Un estudiante que sigue esa instrucción pierde
tiempo. A la vez, la metodología exige verificar cada slice con tests de
aceptación/regresión (sin TDD en este repo, decisión de Samuel 2026-12-11).

## Decisión

- Runtime: solo stdlib. Se elimina `requeriments.txt`; el README lo dice.
- Tests con `pytest` solo en desarrollo, en venv dedicado
  (`~/.venvs/poo-e2`), declarado en `pyproject.toml` como grupo dev:
  `python -m pip install --group dev` o `pytest` según el venv.

## Consecuencias

- Clonar y correr `python3 app.py` funciona sin instalar nada.
- `main` debe proteger el import de `tkinter` solo para entry point gráfico;
  los tests de dominio/servicios no requieren pantalla.
