# T-007 — Verificación final y documentación para estudiantes

- Estado: completado (2026-12-11)
- Historia: Spec, Historia 1
- Seam: suite completa `pytest -q` + recorrido manual pestaña por pestaña

## Objetivo

Cerrar el refactor dejando el repo como material de consulta: todo verde,
docs coherentes, y un recorrido manual que demuestre cada flujo.

## Alcance

- Suite completa verde: `test_validation.py`, `test_domain.py`,
  `test_services.py`, `test_database.py` (compatibilidad ADR-0004)
- Smoke manual: las 6 pestañas; agregar uno de cada, un inválido por tipo,
  verificar limpieza de formulario y mensajes únicos
- README final: qué es, cómo correr, cómo testear, estructura, link a
  `docs/architecture/`, `docs/domain/GLOSSARY.md` y ADRs
- Revisión de código (code-review): sin imports muertos, sin carpetas viejas
  (`datos/`, `dominio/`, `servicios/`, `utilidades/`), `git status` limpio
  salvo lo pedido por Samuel

## Criterios de aceptación

- Given un clon limpio con el venv de desarrollo
- When corro `pytest -q` y luego `python3 app.py`
- Then tests en verde y la app usable en las 6 pestañas

## Puerta de calidad

Revisión de Samuel antes de cualquier commit (los commits solo a pedido).

## Resultado (2026-12-11)

- `pytest -q`: **47 passed** (`test_validation`, `test_domain`,
  `test_services`, `test_database` con compatibilidad de BD antigua,
  `test_ui` del seam `BaseForm`/`EmployeeForm` sin pantalla).
- Smoke UI real (Tk, display :1): formulario válido limpia y avisa una vez
  con ID; inválido (edad 17) muestra un error, no persiste y conserva los
  datos; departamento OK.
- Revisión QA independiente vía subagente (`general`): veredicto "listo con
  observaciones" (M1 estado git, M2 seam de UI sin tests, B1–B4 doc/tipos).
  Todas corregidas: tests de UI en `tests/test_ui.py`, composition root
  corregido a `ui/main_window.py` en docs/código, botón "Guardar" en la
  spec, guarda de import de Tkinter en `app.py`, `bool`/floats rechazados
  en validaciones, y todo staged con `git add -A`.
- Pendiente solo tu revisión y el commit (no se hace commit sin tu pedido).
