# T-001 — Caracterización del comportamiento actual

- Estado: completado (2026-12-11)
- Historia: Spec, Historia 3
- Seam: funciones `utilidades/validaciones`, clases de `dominio/`, servicios
  contra BD temporal (cwd temporal: el repo viejo abre la BD por ruta relativa)

## Objetivo

Fijar con tests ejecutables el comportamiento actual antes de tocar código:
qué se acepta, qué se rechaza y qué bugs conocidos existen.

## Criterios de aceptación

- Given el código original
- When corro la caracterización
- Then quedan fijados: bono de empleado (10%) y administrador (fijo),
  rechazo de menor de edad y salario inválido, validaciones
  nombre/correo/teléfono/fecha/salario/id/horas, y CRUD básico vía servicios
  (agregar/listar/buscar/actualizar/eliminar empleado; agregar al resto)

## Bugs conocidos a documentar (no corregir aquí)

1. `validar_fecha`: una fecha futura se reporta como error de formato.
2. `validar_id` / `validar_horas`: los mensajes "debe ser mayor a 0" quedan
   tapados por el `except` y se vuelven genéricos.
3. `empleados_service.actualizar_empleado`: no asigna el salario validado.
4. `guardar_administrador` (UI): doble mensaje de éxito; persiste sin servicio.
5. `base_form._limpiar` nunca se invoca.

Estos bugs se corrigen en T-004/T-006 con sus tests de regresión.

## Puerta de calidad

La caracterización corre en verde contra el código sin modificar (salvo los
bugs, fijados como comportamiento esperado… no: fijados como *documentados*,
con test que exhibe el mensaje incorrecto y se ajusta en T-004).

## Resultado

Ejecutado el 2026-12-11 contra el código original sin modificar: **34 PASS,
0 FAIL** (script de caracterización en sesión del agente). Confirmados los
5 bugs documentados arriba, más: teléfono no-string lanza `TypeError` y el
dominio aceptaba salario 0. Esta línea base se portó a `tests/` en los
tickets siguientes (sin TDD: tests de aceptación al cerrar cada slice).
