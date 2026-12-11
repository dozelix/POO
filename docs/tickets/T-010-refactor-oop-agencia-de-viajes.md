# T-010 — Auditoría y refactor OOP de Agencia de Viajes (E4)

- Estado: completado (2026-12-11)
- App: `agencia-de-viajes/` (Evaluación 4)
- Seam: `agencia-de-viajes/tests/` (modelos y servicios con repos fake, sin
  MySQL) + `py_compile` de todo el árbol + smoke de arranque sin DB.
  Sin TDD (decisión de proyecto): tests de aceptación al cerrar el slice.

## Auditoría (resumen)

- Compila todo; cero tests. Sin `config.json`/MySQL la app abre vacía:
  `crear_conexion()` devuelve `None` y la UI no avisa (solo prints).
- Seguridad: admin por defecto `admin123` impreso por consola; hash
  SHA-256 sin sal en `Usuario`; `.gitignore` local sin `config.json`.
- Capas a medias: los 4 repos duplican conexión/cursor/cierre/`print`;
  `PaquetesService` saltea `ReservasRepository` y duplica SQL **sin**
  transacción ni `FOR UPDATE`; la UI consulta SQL directo en login/admin.
- Código muerto verificado por grep: `api.py` (312 líneas, cero imports),
  `ReservaService.procesar_nueva_reserva`, `RegisterPage.validate_password`.
- UI monolítica: `ui/tkinter_app.py` (709 líneas, 5 clases), paleta y
  fuentes definidas dentro de `App.__init__` con literales sueltos fuera
  de paleta; 57 `print` en el árbol en vez de logging.

## Slice de refactor

1. **Modelos**: `Destino`, `Paquete`, `Reserva` como `@dataclass`
   (mismos atributos en español); `Usuario` dataclass +
   `hmac.compare_digest` en `verify_password` (hash actual se mantiene
   por compatibilidad con BDs ya sembradas).
2. **Persistencia**: manejo de conexión común (`database.conexion_db()`
   context manager) y `logging` en vez de `print` en repos; guardia en
   `ReservasRepository` cuando el paquete no existe.
3. **Servicios**: `PaquetesService` delega la reserva transaccional en
   `ReservasRepository` (conserva su mensaje de éxito con el nombre del
   paquete). Se elimina `procesar_nueva_reserva` muerto.
4. **UI**: guardas `conn is None` antes de `cursor()` en login/admin;
   paleta/fuentes como constantes de módulo reutilizadas (mismos valores);
   se elimina `validate_password` muerto.
5. **Higiene**: `api.py` → `legacy/` con nota; `servicio_negocio/__init__.py`;
   imports muertos fuera; `.gitignore` local con `config.json`;
   `app.py` verifica el registro del admin y no imprime la clave
   (password por env `AGENCIA_ADMIN_PASSWORD`, default demo documentado);
   `database.py` valida `db_name`, cierra cursor del servidor y su
   `__main__` reutiliza `inicializar_db_completa()`.

## Criterios de aceptación

- Given repos fake
- When proceso una reserva de paquete por `PaquetesService`
- Then la transacción la ejecuta `ReservasRepository` (sin SQL en el servicio)

- Given un paquete inexistente
- When `ReservasRepository.crear_reserva_paquete` lo busca
- Then devuelve `(False, "Paquete no encontrado.")`, no una excepción

- Given el árbol completo
- When corro `py_compile` y los tests de la app
- Then todo verde, y la app sin MySQL avisa por log en vez de romper en UI

## Resultado (2026-12-11)

- Modelos dataclass; `BaseRepository._db()` sobre `database.conexion_db()`;
  logging en repos/database (0 `print` en esas capas); guardia
  "Paquete no encontrado."; `PaquetesService` delega en
  `ReservasRepository` conservando su mensaje con el nombre del paquete.
- `api.py` → `legacy/` con nota; muertos eliminados
  (`procesar_nueva_reserva`, `validate_password`, import `Usuario`);
  guardas `conn is None` en login/admin; paleta a constantes de módulo.
- `app.py`: verifica el registro del admin, clave por
  `AGENCIA_ADMIN_PASSWORD` (default demo avisado), SQL de rol parametrizado.
- Verificación: `tests/test_oop.py` **7 passed** en venv propio
  (`~/.venvs/agencia-viajes`), `py_compile` OK, smoke de ventana real sin
  MySQL OK («Agencia de Viajes» 1200×750, degrada sin crashear).

## Restricción de la consolidadación

Ninguna app comparte código con las demás: son sistemas diferentes.
Todo refactor es **interno a `agencia-de-viajes/`**; prohibido importar
desde `sistema-gestion-empleados/` o `gestion-empleados-indicadores/`
(la regla ya está en el `AGENTS.md` raíz del monorepo).

## Fuera de alcance

- Partir `tkinter_app.py` en módulos por página (slice aparte si se pide)
- Migrar el hash a bcrypt/pbkdf2 (rompe BDs sembradas; queda anotado)
- Quitar el usuario admin por defecto (rompe el primer arranque de la demo)
- Cambiar nombres en español de clases/atributos (identidad de la entrega)
