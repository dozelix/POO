# Evaluación 4 — Agencia de Viajes

Aplicación de escritorio de una agencia de viajes, desarrollada en equipo:
los clientes exploran destinos, reservan paquetes y consultan su
historial; los administradores gestionan destinos, paquetes y todas las
reservas. Interfaz hecha con Tkinter y datos en MySQL.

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

Copia el archivo de ejemplo y completa los datos de tu MySQL local:

```bash
cp config.example.json config.json
```

Edita `config.json` (bloque `MYSQL_CONFIG`: `host`, `user`, `password`,
`database`). Ese archivo tiene credenciales locales, por eso **no** se
sube al repositorio (ya está en `.gitignore`). La clave
`OPENTRIPMAP_API_KEY` del ejemplo solo la usaba una versión antigua en
`legacy/`; la app actual no la necesita.

## Ejecución

```bash
python3 app.py
```

Desde esta carpeta. En el primer arranque la app crea la base y las
tablas, carga 100 destinos y 10 paquetes de ejemplo (datos ficticios de
demostración) y crea un usuario administrador si no existe:

- Correo: `admin@agencia.com`
- Contraseña: la variable de entorno `AGENCIA_ADMIN_PASSWORD` si la
  defines; si no, la clave de demostración `admin123` (la app avisa por
  consola). Cámbiala si la usas fuera de tu máquina local.

Desde el login también puedes crear cuentas nuevas de cliente.

## Estructura

- `modelos/` — clases de datos (destino, paquete, reserva, usuario).
- `persistencia/` — repositorios que hablan con MySQL.
- `servicio_negocio/` — reglas de negocio (login, reservas con control
  de cupos, información de países desde una API pública).
- `ui/` — ventana principal y una página por pantalla (login, registro,
  panel de cliente, panel de administrador); el tema visual está en
  `ui/theme.py`.
- `legacy/` — código de una versión anterior, sin uso; se conserva como
  registro del trabajo del equipo.

El README con el que se entregó originalmente esta app está en
[`README-evaluacion.md`](README-evaluacion.md), y el registro de cambios
del equipo en [`Gemini_Instrucciones.md`](Gemini_Instrucciones.md).

## Tests

```bash
python -m pytest tests -q
```

Los tests no necesitan MySQL: prueban los modelos y las reglas de negocio
con repositorios de ejemplo.
