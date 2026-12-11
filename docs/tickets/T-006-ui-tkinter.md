# T-006 — UI Tkinter unificada

- Estado: completado (2026-12-11)
- Historia: Spec, Historia 2
- Seam: callbacks de `ui/base_form.py` y `ui/employee_view.py` con un
  servicio fake en tests; smoke test manual del flujo completo

## Objetivo

Un solo camino de guardado: `BaseForm` genérico para todas las pestañas
(incluida Empleado), limpieza del formulario tras guardar, un solo
`messagebox` por resultado, y la UI sin imports muertos ni acceso a datos.

## Alcance

- `ui/` en inglés: `base_form.py (BaseForm)`, `employee_view.py`,
  `main_window.py`; se borran `app4.py` y las funciones `guardar_*` globales
- Campos como tuplas `(clave, etiqueta)`: el diccionario del callback usa
  claves estables en inglés, no las etiquetas en español como llaves
- Contrato único: el callback devuelve el id (o `None`) o lanza `ValueError`;
  `BaseForm` muestra éxito/error **una vez** y limpia si tuvo éxito
  (bugs 4 y 5 de T-001: doble mensaje al guardar administrador, `_limpiar`
  nunca invocado)
- Formulario de empleado con campo **Edad** (se elimina el `edad = 18` fijo)
- Sin imports duplicados/muertos (`turtle`, `sqlite3`, `re` fuera de la UI)

## Criterios de aceptación

- Given ingreso un administrador válido
- When presiono Guardar
- Then veo **un** mensaje de éxito con el ID y el formulario queda limpio

- Given ingreso un empleado con edad 17
- When presiono "Guardar Empleado" (o Guardar)
- Then un solo error, nada persistido, formulario conserva lo ingresado

## Fuera de alcance

Grillas de listado en la UI, estilos/temas nuevos.
