"""Composition root grafico: cablea Database, repositorios, servicios y UI.

Ningun servicio crea su propio repositorio; todo se construye aqui.
"""

import tkinter as tk
from pathlib import Path
from tkinter import ttk

from data.administrator_repository import AdministratorRepository
from data.database import Database
from data.department_repository import DepartmentRepository
from data.employee_repository import EmployeeRepository
from data.project_repository import ProjectRepository
from data.report_repository import ReportRepository
from data.time_record_repository import TimeRecordRepository
from services.administrator_service import AdministratorService
from services.department_service import DepartmentService
from services.employee_service import EmployeeService
from services.project_service import ProjectService
from services.report_service import ReportService
from services.time_record_service import TimeRecordService
from ui.base_form import BaseForm
from ui.employee_view import EmployeeForm
from ui.theme import COLORS, FONT, apply_theme


def _build_header(root):
    header = tk.Frame(root, bg=COLORS["header"], padx=24, pady=16)
    header.pack(fill="x")

    titles = tk.Frame(header, bg=COLORS["header"])
    titles.pack(side="left")
    tk.Label(
        titles, text="Sistema de Gestión de Empleados", bg=COLORS["header"], fg="#FFFFFF",
        font=(FONT, 18, "bold"), anchor="w",
    ).pack(anchor="w")
    tk.Label(
        titles,
        text="Empleados · Departamentos · Proyectos · Informes · Registros de tiempo",
        bg=COLORS["header"], fg=COLORS["header_sub"], font=(FONT, 9), anchor="w",
    ).pack(anchor="w", pady=(3, 0))

    tk.Label(
        header, text="Uso interno", bg=COLORS["accent"], fg="#FFFFFF",
        font=(FONT, 9, "bold"), padx=12, pady=6,
    ).pack(side="right")
    return header


def _build_footer(root):
    footer = tk.Frame(root, bg="#E3E9EF", padx=24, pady=8)
    footer.pack(fill="x", side="bottom")
    tk.Label(
        footer, text="Base de datos local · SQLite", bg="#E3E9EF",
        fg=COLORS["muted"], font=(FONT, 8),
    ).pack(side="left")
    tk.Label(
        footer, text="Python · Tkinter (solo stdlib)", bg="#E3E9EF",
        fg=COLORS["muted"], font=(FONT, 8),
    ).pack(side="right")
    return footer


def main():
    db_path = Path(__file__).resolve().parent.parent / "gestion_empleados.db"
    database = Database(db_path)

    employee_service = EmployeeService(EmployeeRepository(database))
    department_service = DepartmentService(DepartmentRepository(database))
    project_service = ProjectService(ProjectRepository(database))
    report_service = ReportService(ReportRepository(database))
    time_record_service = TimeRecordService(TimeRecordRepository(database))
    administrator_service = AdministratorService(AdministratorRepository(database))

    root = tk.Tk()
    root.title("Sistema de Gestión de Empleados")
    root.geometry("1060x660")
    root.minsize(920, 580)
    apply_theme(root)

    _build_header(root)
    _build_footer(root)

    notebook = ttk.Notebook(root)
    notebook.pack(fill="both", expand=True, padx=20, pady=16)

    employee_form = EmployeeForm(notebook, employee_service)
    notebook.add(employee_form, text="Empleados")
    notebook.add(
        BaseForm(
            notebook,
            [("name", "Nombre"), ("manager_id", "ID del gerente")],
            "Departamento",
            lambda d: department_service.add_department(d["name"], d["manager_id"]),
            subtitle="Unidad organizacional y gerente responsable",
            submit_text="Guardar departamento",
        ),
        text="Departamentos",
    )
    notebook.add(
        BaseForm(
            notebook,
            [
                ("name", "Nombre"),
                ("description", "Descripción"),
                ("start_date", "Fecha de inicio (YYYY-MM-DD)"),
            ],
            "Proyecto",
            lambda d: project_service.add_project(d["name"], d["description"], d["start_date"]),
            subtitle="Proyecto y su fecha de inicio",
            submit_text="Guardar proyecto",
        ),
        text="Proyectos",
    )
    notebook.add(
        BaseForm(
            notebook,
            [
                ("type", "Tipo"),
                ("date", "Fecha (YYYY-MM-DD)"),
                ("content", "Contenido"),
                ("administrator_id", "ID del administrador"),
            ],
            "Informe",
            lambda d: report_service.add_report(
                d["type"], d["date"], d["content"], d["administrator_id"]
            ),
            subtitle="Informe emitido por un administrador",
            submit_text="Guardar informe",
        ),
        text="Informes",
    )
    notebook.add(
        BaseForm(
            notebook,
            [
                ("date", "Fecha (YYYY-MM-DD)"),
                ("hours", "Horas"),
                ("description", "Descripción"),
                ("employee_id", "ID del empleado"),
                ("project_id", "ID del proyecto"),
            ],
            "Registro de tiempo",
            lambda d: time_record_service.add_time_record(
                d["date"], d["hours"], d["description"], d["employee_id"], d["project_id"]
            ),
            subtitle="Horas de un empleado en un proyecto",
            submit_text="Guardar registro",
        ),
        text="Registros de tiempo",
    )
    notebook.add(
        BaseForm(
            notebook,
            [("name", "Nombre completo"), ("email", "Correo electrónico"), ("age", "Edad")],
            "Administrador",
            lambda d: administrator_service.add_administrator(d["name"], d["email"], d["age"]),
            subtitle="Administrador del sistema (bono fijo)",
            submit_text="Guardar administrador",
        ),
        text="Administradores",
    )

    def _focus_selected(_event=None):
        try:
            notebook.nametowidget(notebook.select()).focus_first_entry()
        except Exception:
            pass

    notebook.bind("<<NotebookTabChanged>>", _focus_selected)
    root.after(80, employee_form.focus_first_entry)

    root.mainloop()
