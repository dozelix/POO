# T-004 — Validaciones sin bugs de mensaje

- Estado: completado (2026-12-11)
- Historia: Spec, Historia 2
- Seam: tests de `tests/test_validation.py` (funciones puras, sin BD ni UI)

## Objetivo

Corregir los bugs de mensaje documentados en T-001 y endurecer tipos,
manteniendo qué se acepta y qué se rechaza (salvo donde el mensaje era el bug).

## Alcance

- `validar_fecha→validate_date`: parseo y chequeo de futuro por separado;
  una fecha futura dice "no puede ser futura"
- `validate_id`, `validate_hours`: el `except` ya no tapa el mensaje
  "mayor a 0"; entradas no numéricas dan el mensaje genérico
- `validate_phone`: acepta entrada no-string sin explotar con `AttributeError`
- `validate_salary`: resultado asignado por el servicio al actualizar (bug 3)
- Resto de funciones renombradas a inglés (ADR-0001), mensajes en español

## Criterios de aceptación

- Given fecha `2999-01-01`
- When `validate_date(fecha)`
- Then `ValueError` con "futura" en el mensaje

- Given ídem para `id=0` y `horas=0`
- When valido
- Then el mensaje dice que debe ser mayor a 0 (no el genérico)

## Fuera de alcance

Cambiar los umbrales (largos mínimos, rangos) aceptados hoy.
