# POO — Programación Orientada a Objetos

Este repositorio reúne **tres aplicaciones de escritorio hechas en Python**
durante la asignatura de Programación Orientada a Objetos. Cada carpeta es
una aplicación completa e independiente, con su propio README que explica
qué hace, cómo se configura y cómo se ejecuta.

| Evaluación | App (carpeta) | Qué es | Necesita para correr |
|---|---|---|---|
| **E2** | [`sistema-gestion-empleados/`](sistema-gestion-empleados/README.md) | Sistema de Gestión de Empleados: empleados, departamentos, proyectos, informes, administradores y registros de tiempo | Solo Python 3.10+ (la base SQLite se crea sola) |
| **E3** | [`gestion-empleados-indicadores/`](gestion-empleados-indicadores/README.md) | Gestión de Empleados e Indicadores: empleados y proyectos con login por rol, indicadores económicos y backend MySQL | Python 3.10+ y un MySQL local |
| **E4** | [`agencia-de-viajes/`](agencia-de-viajes/README.md) | Agencia de Viajes: destinos, paquetes turísticos, reservas y usuarios | Python 3.10+ y un MySQL local |

> La carpeta se llama como la app; la primera columna indica a qué
> evaluación corresponde cada una.

## Requisitos comunes

- **Python 3.10 o superior** y el paquete del sistema operativo que trae
  Tkinter (en Arch Linux: `tk`; en Debian/Ubuntu: `python3-tk`). Tkinter
  viene con Python: no se instala con pip.
- Las apps E3 y E4 guardan los datos en **MySQL**: necesitas un servidor
  MySQL local (por ejemplo, el de XAMPP) y completar su configuración como
  explica el README de cada una. La E2 usa SQLite y no necesita nada más.

## Cómo correr cada app

Cada app se ejecuta desde su propia carpeta:

```bash
cd sistema-gestion-empleados && python3 app.py             # E2
cd gestion-empleados-indicadores && python3 main.py        # E3 (ver su README)
cd agencia-de-viajes && python3 app.py                     # E4 (ver su README)
```

En el primer arranque, las tres apps crean sus tablas y cargan datos de
ejemplo automáticamente. Esos datos (empleados, usuarios, destinos) son
**ficticios, pensados para practicar**: no son cuentas ni información real.

## Tests

Cada app incluye tests automatizados en su carpeta `tests/`:

```bash
python3 -m pytest sistema-gestion-empleados/tests -q   # E2
cd agencia-de-viajes && python -m pytest tests -q      # E4 (con su venv activo)
cd gestion-empleados-indicadores && python -m pytest tests -q  # E3 (con su venv activo)
```

Para E3/E4 crea primero un entorno virtual e instala sus dependencias
(`requirements.txt` de cada carpeta) además de `pytest`. Los tests no
necesitan MySQL: usan datos y servicios de ejemplo.
