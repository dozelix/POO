# T-014 — Auto-setup y semillas de Gestión de Empleados e Indicadores (E3)

- Estado: completado (2026-12-11)
- App: `gestion-empleados-indicadores/` (solo esta app)
- Seam: `tests/test_seed_data.py` (datos puros, sin MySQL) + `py_compile` +
  import smoke en su venv. Sin TDD. Datos ficticios de demostración.

## Contexto

`__init__database.py` mezclaba todo: conexión root con f-strings de
`CREATE DATABASE/USER/GRANT` sin validar identificadores, DDL de 4 tablas
con un `DROP TABLE IF EXISTS economic_indicators` en **cada arranque**
(los indicadores guardados se perdían siempre), y la semilla demo
hardcodeada inline (departamentos, 10 empleados con claves demo, 5
proyectos). Además `picture`: la conexión de prueba de `setup_database`
nunca se cerraba, `db.py` configuraba logging otra vez al importarse, y
el largo mínimo de contraseña era 6 en `admin_frame` vs 8 en el resto.

## Slice

1. `seed_data.py`: `DEPARTMENTS`, `DEMO_EMPLOYEES` (usuario/clave demo/rol/
   depto) y `DEMO_PROJECTS` como constantes; `insert_demo_data` solo persiste.
   bcrypt se importa arriba en vez de dentro de la función.
2. Identificadores validados con regex (`^[A-Za-z0-9_]+$`) antes de los
   f-strings de DDL; credenciales del `CREATE USER` escapadas como literal.
   La conexión de prueba de `setup_database` se cierra.
3. Fuera el `DROP TABLE economic_indicators`: `CREATE TABLE IF NOT EXISTS`
   como las demás (lo guardado persiste entre arranques, que es lo que la
   UI de indicadores asume al recargar).
4. `database/common/db.py`: fuera el `dictConfig` duplicado al importar
   (la configuración vive en `main.py`/`config.py`).
5. Contraseña mínima unificada a 8 en `admin_frame` (mensaje incluido).
6. Borrado del código muerto: `frontend/historico/` completo y las clases
   `BaseModalWindow`/`EmployeeEditBase` de `frontend/common/ui.py`
   (quedan solo las constantes que la UI viva importa). Verificado por
   grep: cero referencias vivas.

## Criterios de aceptación

- Given `seed_data`
- When reviso `DEMO_PROJECTS`
- Then todo `username` referenciado existe en `DEMO_EMPLOYEES`

- Given el árbol de la app
- When busco `DROP TABLE` en el código vivo
- Then cero resultados

## Resultado (2026-12-11)

- `seed_data.py` con DEPARTMENTS/DEMO_EMPLOYEES/DEMO_PROJECTS;
  `insert_demo_data` solo persiste (bcrypt importado arriba).
- Identificadores validados por regex + credenciales escapadas en el DDL
  de auto-setup; conexion de prueba cerrada.
- Fuera el `DROP TABLE economic_indicators` de cada arranque
  (`IF NOT EXISTS` como las demas); fuera el `dictConfig` duplicado.
- Password minimo unificado a 8 en `admin_frame`.
- `frontend/historico/` eliminado (6 modulos) y `common/ui.py` reducido a
  constantes; cero referencias vivas a lo borrado (grep).
- Verificacion: `tests/test_seed_data.py` 2 passed en venv propio,
  `py_compile` OK en todo el arbol, import smoke sin MySQL OK.

## Fuera de alcance

- Cambiar el esquema de las tablas o las claves demo (datos ficticios)
- Purgar secretos del historial git (rotación en origen, ya advertido)
- Convertir la suite unittest contra MySQL real (T-009 lo dejó anotado)
