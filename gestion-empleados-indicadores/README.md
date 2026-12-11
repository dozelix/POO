# Evaluación 3 — snapshot histórico

Aplicación de gestión de empleados y proyectos con indicadores económicos,
auth de usuarios y backend MySQL (Tkinter + `mysql-connector` + APIs
públicas de indicadores). Es una foto del repo original al momento de la
consolidación; no recibe mantenimiento en este monorepo.

- Origen: [`dozelix/POO-E3`](https://github.com/dozelix/POO-E3), commit
  `94d2619` (2025-12-12).
- Su README original quedó en [`README-evaluacion.md`](README-evaluacion.md).
- **Configuración**: el `.env` con credenciales quedó fuera a propósito.
  Para correrla, crea tu `.env` desde [`.env.example`](.env.example)
  (nombres exactos de variables, valores vacíos) y levanta un MySQL local.
  Dependencias en `requirements.txt`; entry point `main.py`.
- Las credenciales que estuvieron en el repo original público deben rotarse.
- **Refactor OOP/auditoría (T-009/T-014)**: fuera los 6 módulos frontend
  sin uso (movidos a `historico/` en T-009 y eliminados en T-014, junto a
  las clases base muertas de `common/ui.py`); datos demo en `seed_data.py`;
  fuera imports muertos, el
  método `_save_indicator` que fingía guardar, las bitácoras de raíz con
  la contraseña literal, y `str(e)` crudo en `messagebox`. Paleta/fuentes
  en `frontend/common/ui.py`; si la BD no inicializa, la app avisa con un
  warning visible al abrir (no solo por consola). `clean_database.py`
  pide confirmación (o `--yes`). Scripts manuales: `manual_gui.py` y
  `manual_indicadores.py` (ya no son `test_*` recolectables por pytest).
