# T-013 — UI sin SQL directo y servicios desacoplados de Tk (E4)

- Estado: completado (2026-12-11)
- App: `agencia-de-viajes/` (solo esta app)
- Seam: `tests/test_oop.py` (servicios con repos fake) + `py_compile` +
  smoke de ventana sin MySQL. Sin TDD.

## Contexto

Tras T-010/T-011/T-012 quedan tres acoplamientos de capa:

1. `LoginPage` y `AdminDashboard` ejecutan SQL directo con
   `crear_conexion()` desde la UI (rol al entrar, listar/eliminar/editar
   reservas), saltándose repositorios y servicios.
2. `PaisService` (negocio) fabrica objetos `ImageTk.PhotoImage` de Tk y
   los devuelve a la UI: la capa de negocio depende de Tk/PIL-UI.
3. `UsuarioRepository.registrar_nuevo_usuario` abre una segunda conexión
   (vía `obtener_usuario_por_username`) teniendo ya una abierta; y la
   semilla de paquetes son ~40 líneas de tuplas hardcodeadas en
   `database.py`, a diferencia de los destinos (JSON).

## Slice

- `UsuarioRepository.obtener_rol_por_id` + `UsuarioService.obtener_rol`;
  el login deja de consultar SQL.
- `ReservasRepository`: `listar_reservas_globales(filtro_correo)`,
  `eliminar_reserva`, `actualizar_cantidad_personas`; `ReservaService`
  expone los casos de uso admin con su validación (cantidad entera > 0).
  `AdminDashboard` deja de importar `database`.
- `PaisService.obtener_info_pais` devuelve la imagen **PIL** (o `None`);
  `ClientDashboard` crea el `PhotoImage` en el hilo de UI.
- Registro de usuario: chequeo de unicidad con el mismo cursor/conexión.
- Semilla de paquetes a `semillas_paquetes.json` (paquetes + relaciones),
  cargada por `seed_paquetes` con guardas de archivo/JSON.

## Criterios de aceptación

- Given un repo fake de reservas
- When `ReservaService.actualizar_cantidad_reserva` recibe `"abc"` o `0`
- Then devuelve error de validación sin llamar al repositorio

- Given el árbol de `ui/`
- When busco `crear_conexion`
- Then solo aparece en `login_page` vía... nunca: cero SQL en la UI

## Resultado (2026-12-11)

- `obtener_rol_por_id`/`obtener_rol` nuevos; login sin SQL.
- Reservas admin en repo+servicio (`listar_reservas_globales`,
  `eliminar_reserva`, `actualizar_cantidad_reserva` con validacion);
  `AdminDashboard` sin `crear_conexion` (grep en `ui/` = 0).
- `PaisService` devuelve imagen PIL; el dashboard cliente crea el
  `PhotoImage` en el hilo de UI.
- Registro de usuario con chequeo de unicidad en la misma conexion.
- Semilla de paquetes en `semillas_paquetes.json` (10 paquetes,
  29 relaciones) cargada con guardas.
- Verificacion: suite de la app 13 passed; smoke de ventana sin MySQL OK.

## Fuera de alcance

- Cambiar textos/geometría de la UI o las consultas SQL mismas
- Tocar favoritos/historial CSV "en desarrollo"
