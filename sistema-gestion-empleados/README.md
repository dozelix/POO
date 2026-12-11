# Evaluación 2 — Sistema de Gestión de Empleados

> Parte del monorepo [`POO`](../README.md). Esta carpeta es la app activa
> del curso; E3 y E4 son snapshots históricos en `../gestion-empleados-indicadores` y `../agencia-de-viajes`.

Aplicación de escritorio (Tkinter + SQLite, solo biblioteca estándar de
Python) para gestionar empleados, departamentos, proyectos, informes,
administradores y registros de tiempo. Es material académico: el código
está organizado por capas para estudiar POO (herencia, polimorfismo,
dataclasses, inyección de dependencias).

## Ejecución

Requiere Python 3.10+ con Tkinter (en Arch: paquete `tk`; en Debian/Ubuntu:
`python3-tk`). No hay dependencias pip en runtime.

```bash
cd sistema-gestion-empleados   # desde la raiz del monorepo POO
python3 app.py
```

La base de datos `gestion_empleados.db` se crea sola junto a `app.py` si no
existe (está en `.gitignore`: no se versiona).

## Tests

```bash
python3 -m venv .venv
.venv/bin/python -m pip install pytest
.venv/bin/python -m pytest -q
```

## Estructura

| Carpeta | Rol |
|---|---|
| `app.py` | Entry point |
| `ui/` | Ventana Tkinter: `BaseForm` genérico + `EmployeeForm` |
| `services/` | Lógica de negocio: valida, crea la entidad, delega persistencia |
| `domain/` | Entidades POO (`Person` → `Employee`/`Administrator`, el resto dataclasses) |
| `data/` | `Database` (SQLite) + un repositorio por entidad |
| `utilities/` | Validaciones puras (`validation.py`) |
| `tests/` | Tests de aceptación/regresión (pytest) |
| `docs/` | Arquitectura 4+1, glosario, ADRs E2, spec y tickets (la metodología vive en la raíz del monorepo) |

`ui/main_window.py` es el *composition root*: crea la `Database`, los
repositorios y los servicios, y se los entrega a la UI. Ningún servicio
crea su propio repositorio.

## Convenciones

- Identificadores en **inglés** estilo PEP8 (`EmployeeService`,
  `add_employee`); textos de UI y mensajes en español. La equivalencia
  está en [`docs/domain/GLOSSARY.md`](docs/domain/GLOSSARY.md).
- Sin framework web ni ORM: drivers y widgets de la stdlib.
- El esquema SQLite conserva los nombres originales de tablas y columnas:
  una BD creada por la versión anterior sigue funcionando ([ADR-0004](docs/adr/0004-esquema-sqlite-preservado.md)).

## Documentación de ingeniería

- [Metodología de ingeniería de software agéntica](../docs/metodologia/metodologia.md)
- [Arquitectura 4+1](docs/architecture/arquitectura.md)
- [Glosario de dominio](docs/domain/GLOSSARY.md)
- [Spec del refactor académico](docs/specs/refactor-academico.md)
- [Tickets (T-001 … T-008)](docs/tickets/)
