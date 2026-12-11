# Evaluación 3 — Gestión de Empleados e Indicadores

Aplicación de escritorio para gestionar empleados, departamentos y
proyectos, con login por rol (administrador/empleado), consulta de
indicadores económicos (por ejemplo, la UF) desde una API pública y
persistencia en MySQL. Interfaz hecha con Tkinter.

## Antes de correrla

Necesitas:

- **Python 3.10+** y el paquete de Tkinter de tu sistema (Arch: `tk`;
  Debian/Ubuntu: `python3-tk`). Tkinter no se instala con pip.
- **Un MySQL local** corriendo (por ejemplo, el de XAMPP).
- Las dependencias de Python, en un entorno virtual:

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
```

## Configuración

Copia el archivo de ejemplo y completa tus datos locales:

```bash
cp .env.example .env
```

Claves importantes de `.env`:

- `MYSQL_HOST`, `MYSQL_DATABASE`, `MYSQL_USER`, `MYSQL_PASSWORD`:
  la base que usará la app.
- `MYSQL_ADMIN_USER` y `MYSQL_ADMIN_PASSWORD`: cuenta local de MySQL con
  permisos para crear bases y usuarios. En el primer arranque la app los
  usa para crear la base y el usuario de la app si aún no existen. Si
  prefieres crearlos tú a mano, puedes dejarlos vacíos.

Nunca subas tu `.env` real al repositorio (ya está en `.gitignore`).

## Ejecución

```bash
python3 main.py
```

Desde esta carpeta. En el primer arranque la app crea las tablas y, si la
tabla de empleados está vacía, carga datos de demostración (departamentos,
10 empleados ficticios y 5 proyectos, definidos en `seed_data.py`).

**Cuentas de demostración** (datos inventados para practicar):

| Usuario | Contraseña | Rol |
|---|---|---|
| `admin` | `admin1234` | Administrador |
| `beel` | `12345678` | Empleado |
| `juan_perez` y otros 7 | `password123` | Empleado |

Si MySQL no está disponible al abrir, verás un aviso en pantalla y la app
seguirá en «modo degradado» (listados vacíos): revisa tu `.env` y que el
servidor esté corriendo.

## Estructura

- `frontend/` — ventanas Tkinter (login, panel de administrador, empleado).
- `backend/services/` — lógica de negocio (auth, empleados, proyectos,
  departamentos, indicadores); `backend/validators/` — validaciones.
- `database/` — acceso a datos MySQL (patrón DAO/CRUD genérico).
- `seed_data.py` — datos ficticios de demostración.
- `clean_database.py` — script para borrar los datos de la base
  (pide confirmación; `--yes` la omite). Úsalo con cuidado.

El README con el que se entregó originalmente esta app está en
[`README-evaluacion.md`](README-evaluacion.md).

## Tests

```bash
python -m pytest tests -q
```

Esa carpeta (`tests/`) contiene tests que no necesitan MySQL. Además hay
scripts manuales en la raíz: `manual_gui.py` (abre la app) y
`manual_indicadores.py` (consulta la API de indicadores; requiere
internet). Los archivos `test_crud_*.py` son pruebas de integración
contra un MySQL real: úsalos solo con una base de práctica, porque
escriben y borran datos.
