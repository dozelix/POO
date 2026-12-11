# POO — Programación Orientada a Objetos

Monorepo académico de la asignatura POO. Dentro del repo, cada proyecto vive
en una carpeta **con el nombre de su app** (no con el código de la
evaluación). Esta tabla es el mapa: qué evaluación corresponde a cada app.

| Evaluación | App (carpeta en este repo) | Sistema | Stack | Estado |
|---|---|---|---|---|
| **E2** | [`sistema-gestion-empleados/`](sistema-gestion-empleados/README.md) | Sistema de Gestión de Empleados: empleados, departamentos, proyectos, informes, administradores y registros de tiempo | Tkinter + SQLite (solo stdlib) | **App activa**: refactorizada, con tests |
| **E3** | [`gestion-empleados-indicadores/`](gestion-empleados-indicadores/README.md) | Gestión de Empleados e Indicadores: empleados/proyectos con auth, indicadores económicos y backend MySQL | Tkinter + MySQL + APIs de indicadores | Snapshot histórico |
| **E4** | [`agencia-de-viajes/`](agencia-de-viajes/README.md) | Sistema de Gestión de Agencia de Viajes: destinos, paquetes, reservas y usuarios (trabajo en equipo) | Tkinter + MySQL | Snapshot histórico |

> La carpeta se llama como la app; la **evaluación** que representa cada una
> está en la primera columna y en el README de cada carpeta.

## Ejecutar cada app

Cada app se corre desde su carpeta; revisa su README para requisitos:

```bash
cd sistema-gestion-empleados && python3 app.py   # E2, sin dependencias pip
```

Las apps E3 y E4 necesitan su configuración local (`.env` / `config.json`
desde los `.example` versionados) y un MySQL propio: ver sus README.

## Tests (E2)

```bash
python3 -m pytest -q        # desde la raiz: solo corre la suite de E2
# o dentro de sistema-gestion-empleados/ con su venv de desarrollo
```

## Notas de seguridad

Los `.env` y `config.json` con credenciales de E3/E4 **no** se copiaron a
este repo (solo `*.example` con placeholders). Las credenciales que vivieron
en los repos originales públicos deben rotarse en origen.

## Historia

Los repos originales por evaluación siguen públicos como archivo histórico:
[`dozelix/POO-E2`](https://github.com/dozelix/POO-E2),
[`dozelix/POO-E3`](https://github.com/dozelix/POO-E3) y
[`dozelix/POO-E4`](https://github.com/dozelix/POO-E4).
Este repo (`dozelix/POO`) es desde ahora la única dirección del curso.
La decisión de consolidar está en
[`docs/adr/0005-monorepo-poo.md`](docs/adr/0005-monorepo-poo.md) y el cambio
de nombres de carpeta en
[`docs/adr/0006-apps-por-nombre.md`](docs/adr/0006-apps-por-nombre.md).

## Metodología

Ingeniería de software agéntica (spec → tickets → slices → review, sin TDD):
[`docs/metodologia/metodologia.md`](docs/metodologia/metodologia.md).
