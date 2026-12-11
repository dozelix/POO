# T-011 — Partir la UI monolítica de Agencia de Viajes en módulos por página

- Estado: completado (2026-12-11)
- App: `agencia-de-viajes/` (solo esta app; sin compartir código con E2/E3)
- Seam: `tests/test_ui_structure.py` (módulos importan, PAGES completo) +
  smoke de ventana real sin MySQL + suite OOP previa en verde. Sin TDD.

## Contexto

`ui/tkinter_app.py` (709+ líneas) concentra la ventana `App`, la paleta,
la instanciación global de servicios al importar, y las 4 páginas
(Login, Registro, panel cliente, panel admin). Los servicios son globales
de módulo y la navegación referencia las clases entre sí.

## Slice

- `ui/theme.py`: paleta/fuentes como constantes de módulo (mismos valores).
- `ui/login_page.py`, `ui/register_page.py`, `ui/client_dashboard.py`,
  `ui/admin_dashboard.py`: una clase por archivo; acceden a los servicios
  vía `self.controller.<servicio>` (sin globales de módulo).
- `ui/app_window.py`: `App` crea los servicios como atributos, registra
  las páginas en `PAGES` por nombre (`login/register/client/admin`) y
  `show_frame(nombre)` navega sin imports cruzados entre páginas.
- `ui/tkinter_app.py` queda como shim de compatibilidad (`from ui.app_window
  import App`): `app.py` no cambia.

## Criterios de aceptación

- Given la raíz de la app
- When importo `ui.tkinter_app`
- Then `App` existe y `ui.app_window.PAGES` tiene las 4 páginas

- Given la app sin MySQL ni config.json
- When construyo la ventana
- Then abre en el login sin crashear (degrada igual que antes)

## Resultado (2026-12-11)

- Páginas en `ui/login_page.py`, `register_page.py`, `client_dashboard.py`,
  `admin_dashboard.py`; tema en `ui/theme.py`; `App` en `ui/app_window.py`
  con servicios como atributos del controller y navegación por nombre.
- `ui/tkinter_app.py` quedó como shim (`from ui.app_window import App`).
- Verificación: tests de estructura en verde; smoke real sin MySQL:
  ventana 1200×750, frames `{login, register, client, admin}` y navegación
  `login↔register` OK.

## Fuera de alcance

- Cambiar textos, geometría, estilos o el SQL directo del admin/login
- Mover la lógica de páginas a los servicios (sigue en la UI, como estaba)
