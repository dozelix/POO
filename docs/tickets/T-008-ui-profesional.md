# T-008 — UI profesional

- Estado: completado (2026-12-11)
- Historia: Spec, Historias 1 y 2
- Seam: `tests/test_ui.py` (feedback de `BaseForm` sin pantalla) + smoke UI real

## Objetivo

Que la ventana se vea como una herramienta: jerarquía visual clara, espaciado
consistente y feedback inmediato, sin cambiar reglas de negocio ni el
contrato campo→servicio de T-006.

## Alcance

- Tema ttk (`clam`) centralizado en `ui/theme.py`: paleta slate/azul,
  fuentes DejaVu Sans, entradas con padding y foco destacado, botón primario
- `main_window`: header oscuro con título/subtítulo y badge, notebook con
  pestañas destacadas, footer con contexto (SQLite/stdlib); ventana
  1060×660 con mínimo 920×580
- `BaseForm`: tarjeta blanca sobre fondo suave, título + subtítulo,
  campos en grilla de 2 columnas (etiqueta sobre el campo), botón primario
  de ancho completo con texto propio por entidad, Enter = guardar,
  foco al primer campo al cambiar de pestaña
- Feedback **inline** bajo el botón (éxito verde / error rojo) en vez de
  `messagebox` modal: un solo mensaje, el formulario se limpia solo si el
  guardado tuvo éxito (contrato de T-006 intacto, cambia el canal visual)

## Criterios de aceptación

- Given ingreso un administrador válido
- When presiono su botón
- Then veo el aviso de éxito inline una vez, con el ID, y el formulario limpio

- Given ingreso una edad de 17 en Empleados
- When presiono "Guardar empleado" (o Enter)
- Then el error se ve inline, nada persiste y los datos quedan en el form

## Resultado (2026-12-11)

- Tema `ui/theme.py` (clam, paleta slate/azul), header «Sistema de Gestión de
  Empleados» + badge «Uso interno», footer, tarjetas y feedback inline.
- Verificado: 48 tests en verde; smoke real con feedback inline y Enter;
  captura de ventana revisada visualmente.
- El feedback dejó de ser `messagebox`: T-006 se mantiene en contrato
  (un aviso, limpia solo tras éxito), cambia el canal a inline.

## Fuera de alcance

- Grillas/listados de registros, menús, iconos de archivo, temas claro/oscuro
- Cambiar servicios, repositorios o el esquema SQLite
