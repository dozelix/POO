# T-005 — Servicios con inyección y repositorios por entidad

- Estado: completado (2026-12-11)
- Historia: Spec, Historias 2 y 3 · ADR-0002, ADR-0004
- Seam: tests de `tests/test_services.py` con `Database` en `tmp_path`;
  el servicio recibe el repositorio ya construido

## Objetivo

Eliminar la clase Dios `datos/repositorio.py` y el auto-instanciamiento en
cada servicio. Una sola `Database`, un repositorio por entidad que persiste
la entidad de dominio (no primitivos sueltos), servicios que solo validan y
orquestan, `ui/main_window.py` como composition root.

## Alcance

- `data/database.py` (`Database`: `connect()` context manager + `create_tables()`)
  y `data/{employee,department,project,report,time_record,administrator}_repository.py`
- `services/` → inglés (`EmployeeService`, …) + **nuevo `AdministratorService`**
  (la UI deja de persistir administradores directo; bug 4 de T-001)
- Servicios reciben repositorio por constructor; `app.py` cablea todo
- CRUD simétrico por entidad: `add_*`, `list_*`, `delete_*`; empleado además
  `get_*_by_id` y `update_*` (como antes). Esquema SQLite intacto (ADR-0004)
- Tests de integración: roundtrip agregar→listar/buscar→actualizar→eliminar
  por entidad; inválido no persiste nada

## Criterios de aceptación

- Given `Database(tmp_path / "t.db")` y servicios construidos sobre ella
- When agrego y luego listo un empleado válido
- Then aparece con los datos ingresados y el salario como número (float)

- Given una BD creada con el esquema original (SQL de ADR-0004)
- When la abro con el código nuevo
- Then leo y escribo sin errores ni migración

## Fuera de alcance

Cambiar la UI (T-006), FKs nuevas (ADR-0004).
