# Arquitectura — POO-E2

Vista 4+1 resumida para un proyecto académico de un solo proceso.

## Vista lógica (capas)

```mermaid
flowchart TD
    UI["ui/ — Tkinter<br/>BaseForm, EmployeeForm"] --> SVC["services/<br/>validan y orquestan"]
    SVC --> DOM["domain/<br/>Person, Employee, Administrator…"]
    SVC --> VAL["utilities/<br/>validation.py (puro)"]
    SVC --> DATA["data/<br/>Database + repositorios por entidad"]
    DATA --> DB[("gestion_empleados.db<br/>SQLite")]
```

- `ui/` solo recoge datos del formulario y muestra mensajes; no valida ni persiste.
- `services/` es el seam principal: valida con `utilities/`, construye la
  entidad de `domain/` y delega en el repositorio inyectado.
- `domain/` contiene las reglas propias del objeto (edad mínima, salario
  positivo, bono polimórfico). Sin conocimiento de Tkinter ni SQLite.
- `data/` persiste; los repositorios reciben entidades y devuelven ids/dicts.
- `ui/main_window.py` es el *composition root*: crea `Database`,
  repositorios y servicios, arma las pestañas y corre el `mainloop`
  (ADR-0002). `app.py` solo delega en su `main()`. Ningún servicio crea su
  propio repositorio.

## Vista de desarrollo (estructura)

```
app.py                  # entry point (delega en ui/main_window.py)
domain/                 # person, employee, administrator, department,
                        # project, time_record, report
data/                   # database.py + un repositorio por entidad
services/               # un servicio por entidad (+ administrator)
utilities/validation.py # funciones puras de validación
ui/                     # main_window.py (composition root + mainloop),
                        # base_form.py, employee_view.py
tests/                  # caracterización + regresión (pytest)
```

## Vista de procesos

Un solo proceso, un hilo: `tk.Tk().mainloop()`. Cada acción de la UI abre una
conexión SQLite corta vía `Database.connect()`. Sin concurrencia: apropiado
para el alcance académico (ADR-0002).

## Vista física y datos

Un archivo SQLite, `gestion_empleados.db`, creado automáticamente junto a
`app.py` si no existe. No se versiona en git.

Esquema (preservado del código original, ADR-0004):

| Tabla | Columnas |
|---|---|
| `empleado` | id, nombre, direccion, telefono, correo, fecha_inicio, salario, departamento_id |
| `departamento` | id, nombre, gerente_id |
| `proyecto` | id, nombre, descripcion, fecha_inicio |
| `registro_tiempo` | id, fecha, horas, descripcion, empleado_id, proyecto_id |
| `administrador` | id, nombre, correo |
| `informe` | id, tipo, fecha, contenido, administrador_id |

Los nombres de tablas/columnas no cambian: una BD creada por la versión
anterior sigue funcionando sin migración.
