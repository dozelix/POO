# T-009 — Auditoría y refactor OOP de Gestión de Empleados e Indicadores (E3)

- Estado: completado (2026-12-11)
- App: `gestion-empleados-indicadores/` (Evaluación 3)
- Seam: `py_compile` de los 48 `.py` + import smoke sin MySQL/red +
  `manual_indicadores.py` como script (exit code real). Sin TDD.

## Auditoría (resumen)

- Backend ya es OOP razonable (services/validators/`BaseCRUD`), pero la
  frontend arrastra 6 módulos huérfanos nunca importados ni registrados
  en `main.py` (ventanas duplicadas que compiten con los diálogos inline
  vivos de `AdminFrame`), más `frontend/common/ui.py` con clases muertas.
- `employee_frame._save_indicator`: método nunca llamado que finge éxito
  con un `showinfo` sin guardar nada (TODO incluido).
- Raíz con bitácoras contradictorias (`CHANGES_MADE.txt`,
  `RESUMEN_FINAL.txt`, `STATUS_UPDATE.md`) que además contienen la
  contraseña literal de la BD.
- `.env.example` con 7 variables muertas y placeholders vacíos que, al
  copiarse tal cual, dejan `MYSQL_HOST=''` (get_env no trata `''` como
  ausente). `config.py` ya perdió el password por defecto (commit previo
  de requirements/config en curso).
- Scripts `test_gui.py` (cwd Windows hardcodeado) y
  `test_indicators_simple.py` (funciones `test_*` sin asserts: pytest los
  recolecta y da verde falso) ensucian la suite; `test_crud_forms.py`
  incluye una clase tautológica (`assertTrue(True)`).
- Imports muertos verificados por AST en ~12 archivos; arranque degradado
  sin BD solo se avisa por consola (el login miente "credenciales
  incorrectos"); `clean_database.py` borra sin confirmación.
- La UI viva hardcodea paleta/fuentes por copy-paste en cada frame, pese
  a existir `frontend/common/ui.py` (cuyas constantes nadie importa).

## Slice de refactor

1. **Higiene**: borrar las 3 bitácoras de raíz; `.env.example` solo con
   variables vivas y placeholders no-secretos; `.gitignore` local suma
   `__pycache__/`, `*.log`, `.env`; imports muertos fuera y duplicados
   fusionados (`db.py`, `department_service.py`).
2. **Clases huérfanas**: los 6 módulos frontend sin uso pasan a
   `frontend/historico/` con nota (efecto runtime cero, verificado por
   grep); se elimina `_save_indicator` muerto de `employee_frame.py`.
3. **UI sin re-theme**: constantes `COLOR_HEADER`, `COLOR_SEARCH`,
   `FONT_HEADER` en `frontend/common/ui.py` y reemplazo de literales en
   los frames vivos (admin, employee, login, create_employee,
   create_project), mismos valores.
4. **Robustez**: `get_env` trata `''` como ausente; warning visible al
   arrancar si la BD no inicializó; `clean_database.py` pide
   confirmación salvo `--yes`.
5. **Tests honestos**: `test_gui.py` → `manual_gui.py` (cwd relativo al
   archivo); `test_indicators_simple.py` → `manual_indicadores.py` con
   funciones `check_*`; fuera la clase tautológica de `test_crud_forms`.

## Criterios de aceptación

- Given el árbol completo
- When corro `py_compile` sobre los 48 `.py` (menos los eliminados)
- Then sin errores y `grep` de imports confirma cero referencias a los
  módulos movidos a `historico/`

- Given un `.env` copiado desde `.env.example` sin editar
- When `config.get_env('MYSQL_HOST', 'localhost')`
- Then devuelve `localhost` (el `''` no rompe el arranque)

## Resultado (2026-12-11)

- Borradas las 3 bitácoras de raíz (contenían la contraseña literal; el
  secreto sigue en historiales viejos: la rotación en origen es el fix).
- 6 módulos huérfanos → `frontend/historico/` con nota; `_save_indicator`
  eliminado; imports muertos fuera (AST) y duplicados fusionados.
- Constantes `COLOR_HEADER/COLOR_SEARCH/FONT_HEADER` en `common/ui.py`
  usadas por los frames vivos (mismos valores); `str(e)` crudo fuera de
  los `messagebox` (~13 sitios) con mensajes genéricos por operación.
- `get_env` trata `''` como ausente; warning visible si la BD no
  inicializa; `clean_database.py` con confirmación/`--yes` y EOF seguro.
- `test_gui.py`→`manual_gui.py` (cwd relativo), `test_indicators_simple.py`
  →`manual_indicadores.py` (`check_*`), tautología eliminada.
- Verificación: `py_compile` OK en todo el árbol; import smoke en venv
  propio (`~/.venvs/gestion-indicadores`) sin MySQL/red: config sin
  password por defecto, `import main` OK; cancelación de
  `clean_database.py` con `n` y con EOF: exit 0, nada borrado.

## Fuera de alcance

- Registrar los frames huérfanos o reemplazar los diálogos inline de Admin
- Auto-setup de BD, seeds, DROP de `economic_indicators`, usuarios demo
- Convertir la suite unittest contra MySQL real a pytest con fixtures
- Fallback SSL `verify=False` y reglas de password dispares (ticket aparte)
- Purgar el secreto del historial git (la rotación en origen es el fix real)
