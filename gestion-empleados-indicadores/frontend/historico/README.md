# frontend/historico/ — módulos sin uso, conservados como evidencia

Estos 6 módulos fueron la primera versión de la UI por frames/ventanas
(`main_app`, `create_employee_window`, `project_panel`,
`create_department_frame`, `edit_employee_frame`,
`edit_department_frame`). Nadie los importa ni los registra en `main.py`:
la UI viva usa los frames de `frontend/` y los diálogos inline de
`AdminFrame`. Se conservan aquí (fuera del árbol ejecutable) como registro
de la Evaluación 3; no importarlos desde código vivo.

Nota: `project_panel.py` contiene en realidad `UpdateEmployeeWindow`
(el nombre del archivo es histórico).
