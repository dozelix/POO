# Spec — Refactor académico POO-E2

## Historia 1 — Estudiante que consulta el repo

> Como estudiante nuevo quiero leer un código en inglés PEP8, organizado por
> capas y con glosario, para entender POO sin tropezar con la tubería.

- **Given** clono el repo en una máquina sin paquetes extra
- **When** ejecuto `python3 app.py`
- **Then** la ventana abre y la BD se crea sola, sin pasos previos

## Historia 2 — Usuario que gestiona empleados

> Como usuario quiero registrar empleados, departamentos, proyectos,
> informes, administradores y registros de tiempo desde la UI, con errores
> claros, para llevar el control sin tocar la BD a mano.

- **Given** ingreso datos inválidos (fecha futura, salario no numérico)
- **When** presiono Guardar
- **Then** veo un solo mensaje de error que describe el problema real y
  ningún registro queda guardado a medias

- **Given** ingreso un empleado válido en el formulario de empleados
- **When** presiono "Guardar"
- **Then** el formulario se limpia y veo el ID asignado

## Historia 3 — Mantenedor que refactoriza

> Como mantenedor quiero tests que fijen el comportamiento actual para poder
> refactor con la seguridad de no romper nada sin darme cuenta.

- **Given** la suite de caracterización de T-001
- **When** aplico cualquier slice posterior
- **Then** la suite sigue verde o el cambio es un bugfix declarado en su ticket

## Fuera de alcance

- Listados/grillas en la UI (solo existen métodos de listado en servicios)
- FKs con enforcement y migración de esquema (ADR-0004)
- Framework web u ORM: sigue siendo Tkinter + SQLite stdlib
