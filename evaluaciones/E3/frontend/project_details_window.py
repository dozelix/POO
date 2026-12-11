import tkinter as tk
from tkinter import ttk, messagebox
from typing import Any, Dict, List

class ProjectDetailsWindow(tk.Toplevel):
    """Ventana modal que muestra detalles de un proyecto y empleados asignados."""

    def __init__(self, parent, project_id: int, project_service, employee_service):
        super().__init__(parent)
        self.title("Detalles del Proyecto")
        self.geometry("600x400")
        self.resizable(False, False)
        self.transient(parent)
        self.grab_set()

        self.project_id = project_id
        self.project_service = project_service
        self.employee_service = employee_service

        self._build_ui()
        self._load_data()

    def _build_ui(self):
        header = tk.Label(self, text="Detalles del Proyecto", font=("Arial", 14, "bold"))
        header.pack(pady=8)

        self.info_frame = tk.Frame(self)
        self.info_frame.pack(fill="x", padx=12)

        tk.Label(self.info_frame, text="Título:", font=("Arial", 10, "bold")).grid(row=0, column=0, sticky="w")
        self.title_label = tk.Label(self.info_frame, text="-")
        self.title_label.grid(row=0, column=1, sticky="w")

        tk.Label(self.info_frame, text="Descripción:", font=("Arial", 10, "bold")).grid(row=1, column=0, sticky="nw")
        self.desc_text = tk.Text(self.info_frame, height=4, width=60, wrap="word", state="disabled")
        self.desc_text.grid(row=1, column=1, sticky="w")

        tk.Label(self.info_frame, text="Estado:", font=("Arial", 10, "bold")).grid(row=2, column=0, sticky="w")
        self.estado_label = tk.Label(self.info_frame, text="-")
        self.estado_label.grid(row=2, column=1, sticky="w")

        tk.Label(self.info_frame, text="Fecha Vencimiento:", font=("Arial", 10, "bold")).grid(row=3, column=0, sticky="w")
        self.due_label = tk.Label(self.info_frame, text="-")
        self.due_label.grid(row=3, column=1, sticky="w")

        # Lista de empleados asignados
        tk.Label(self, text="Empleados asignados:", font=("Arial", 11, "bold")).pack(pady=(10, 0))

        tree_frame = tk.Frame(self)
        tree_frame.pack(fill="both", expand=True, padx=12, pady=6)

        self.emps_tree = ttk.Treeview(tree_frame, columns=("ID", "Usuario", "Rol", "Dept"), show="headings", height=8)
        self.emps_tree.pack(side="left", fill="both", expand=True)

        scrollbar = ttk.Scrollbar(tree_frame, command=self.emps_tree.yview)
        scrollbar.pack(side="right", fill="y")
        self.emps_tree.config(yscrollcommand=scrollbar.set)

        self.emps_tree.heading("ID", text="ID")
        self.emps_tree.heading("Usuario", text="Usuario")
        self.emps_tree.heading("Rol", text="Rol")
        self.emps_tree.heading("Dept", text="Departamento")

        self.emps_tree.column("ID", width=50)
        self.emps_tree.column("Usuario", width=150)
        self.emps_tree.column("Rol", width=100)
        self.emps_tree.column("Dept", width=150)

        # Footer buttons
        footer = tk.Frame(self)
        footer.pack(fill="x", pady=8)

        ttk.Button(footer, text="Cerrar", command=self._on_close).pack(side="right", padx=10)

    def _load_data(self):
        try:
            project = self.project_service.get_project_by_id(self.project_id)
            if not project:
                messagebox.showerror("Error", "Proyecto no encontrado.")
                self.destroy()
                return

            self.title_label.config(text=project.get('title', '-'))
            self.desc_text.config(state="normal")
            self.desc_text.delete('1.0', tk.END)
            self.desc_text.insert(tk.END, project.get('description', '-'))
            self.desc_text.config(state="disabled")
            self.estado_label.config(text=project.get('status', '-'))
            self.due_label.config(text=project.get('due_date', '-') )

            # Obtener el empleado asignado (modelo: único empleado por proyecto)
            self.emps_tree.delete(*self.emps_tree.get_children())
            emp_id = project.get('employee_id') or project.get('assigned_to')
            if emp_id:
                try:
                    emp = None
                    if self.employee_service and hasattr(self.employee_service, 'get_by_id'):
                        emp = self.employee_service.get_by_id(int(emp_id))
                    elif self.employee_service and hasattr(self.employee_service, 'get_all_employees'):
                        # Fallback: buscar en la lista completa
                        all_emps = self.employee_service.get_all_employees()
                        for e in all_emps:
                            if int(e.get('employee_id')) == int(emp_id):
                                emp = e
                                break

                    if emp:
                        self.emps_tree.insert('', 'end', values=(
                            emp.get('employee_id'),
                            emp.get('username'),
                            emp.get('rol'),
                            emp.get('department_id')
                        ))
                    else:
                        # Si no existe empleado, mostrar mensaje
                        self.emps_tree.insert('', 'end', values=("N/A", "Empleado no encontrado", "", ""))
                except Exception:
                    self.emps_tree.insert('', 'end', values=("N/A", "Empleado desconocido", "", ""))
        except Exception as e:
            messagebox.showerror("Error", f"No se pudo cargar detalles: {e}")
            self.destroy()

    def _on_close(self):
        self.grab_release()
        self.destroy()
