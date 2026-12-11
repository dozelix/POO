# ADR-0002 — Una Database, repositorios por entidad, servicios con inyección

- Estado: aceptado (2026-12-11)

## Contexto

`datos/repositorio.py` era una clase Dios (6 entidades, CRUD asimétrico) y
cada servicio instanciaba su propio repositorio, con lo que `crear_tablas()`
corrían 5+ veces al arrancar. La UI además persistía administradores saltando
la capa de servicios.

## Decisión

- `data/database.py`: única dueña de conexiones y de `create_tables()`.
- Un repositorio por entidad en `data/` (`EmployeeRepository`, etc.), que
  recibe la entidad de dominio y usa `Database` compartida.
- Los servicios reciben su repositorio por constructor (inyección); `app.py`
  `ui/main_window.py` es el composition root que cablea todo (`app.py` solo delega).
- `AdministratorService` nuevo: la UI ya no toca repositorios directo.

## Consecuencias

- Los tests instancian servicios contra una BD temporal sin parchear rutas
  globales: el seam de test es el constructor.
- Más archivos (uno por entidad), cada uno chico y legible: deseable en un
  repo didáctico (SRP visible en el árbol).
