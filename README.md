# POO — Programación Orientada a Objetos

Monorepo académico de la asignatura POO. Agrupa las evaluaciones como
proyectos independientes y ejecutables; cada carpeta tiene su propio
README, dependencias y forma de ejecución. Decisión en
[`docs/adr/0005-monorepo-poo.md`](docs/adr/0005-monorepo-poo.md).

| Evaluación | Sistema | Stack | Estado |
|---|---|---|---|
| [E2](evaluaciones/E2/README.md) | Sistema de Gestión de Empleados | Tkinter + SQLite (solo stdlib) | Refactorizada, con tests — es la app activa |
| [E3](evaluaciones/E3/README.md) | Gestión de empleados e indicadores, con auth | Tkinter + MySQL + APIs de indicadores | Snapshot histórico |
| [E4](evaluaciones/E4/README.md) | Destinos, paquetes y reservas de viaje | Tkinter + MySQL | Snapshot histórico, trabajo en equipo |

## Ejecutar cada evaluación

Cada proyecto se corre desde su carpeta; revisa su README para requisitos:

```bash
cd evaluaciones/E2 && python3 app.py   # sin dependencias pip
```

Los snapshots E3/E4 necesitan su configuración local (`.env` / `config.json`
desde los `.example` versionados) y un MySQL propio: ver sus README.

## Tests (E2)

```bash
python3 -m pytest -q        # desde la raiz: solo corre la suite de E2
# o dentro de evaluaciones/E2 con su venv de desarrollo
```

## Notas de seguridad

Los `.env` y `config.json` con credenciales de E3/E4 **no** se copiaron a
este repo (solo `*.example` con placeholders). Las credenciales que vivieron
en los repos originales públicos deben rotarse en origen.

## Historia

Los repos originales siguen públicos como archivo histórico:
[`dozelix/POO-E2`](https://github.com/dozelix/POO-E2),
[`dozelix/POO-E3`](https://github.com/dozelix/POO-E3) y
[`dozelix/POO-E4`](https://github.com/dozelix/POO-E4).
Este repo (`dozelix/POO`) es desde ahora la única dirección del curso.

## Metodología

Ingeniería de software agéntica (spec → tickets → slices → review, sin TDD):
[`docs/metodologia/metodologia.md`](docs/metodologia/metodologia.md).
