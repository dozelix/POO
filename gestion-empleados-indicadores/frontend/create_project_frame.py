import tkinter as tk
from tkinter import ttk, messagebox
from frontend.common.ui import COLOR_HEADER, FONT_HEADER
from typing import Dict, Any
from datetime import datetime
import logging

logger = logging.getLogger(__name__)


class CreateProjectFrame(tk.Frame):
    """
    Frame para crear un nuevo proyecto.
    """

    def __init__(self, parent, controller, services: Dict[str, Any]):
        super().__init__(parent)
        self.controller = controller
        
        # Inyección de servicios
        self.project_service = services.get('project')
        self.employee_service = services.get('employee')
        
        if not all([self.project_service, self.employee_service]):
            messagebox.showerror("Error", "Servicios no inyectados correctamente.")
            return
        
        self.employees = []
        
        self._create_ui()

    def _create_ui(self):
        """Crea la interfaz del frame."""
        # Header
        header = tk.Label(
            self,
            text="CREAR NUEVO PROYECTO",
            font=FONT_HEADER,
            bg=COLOR_HEADER,
            fg='white',
            pady=10
        )
        header.pack(fill="x")

        # Contenido
        content_frame = tk.Frame(self, bg='white')
        content_frame.pack(fill="both", expand=True, padx=40, pady=20)

        # Título
        tk.Label(content_frame, text="Título del Proyecto:", font=('Arial', 11, 'bold'), bg='white').pack(anchor="w", pady=(10, 5))
        self.title_entry = tk.Entry(content_frame, width=50, font=('Arial', 11))
        self.title_entry.pack(anchor="w", fill="x", pady=(0, 15))

        # Descripción
        tk.Label(content_frame, text="Descripción:", font=('Arial', 11, 'bold'), bg='white').pack(anchor="w", pady=(10, 5))
        self.desc_entry = tk.Entry(content_frame, width=50, font=('Arial', 11))
        self.desc_entry.pack(anchor="w", fill="x", pady=(0, 15))

        # Empleado
        tk.Label(content_frame, text="Asignar a Empleado:", font=('Arial', 11, 'bold'), bg='white').pack(anchor="w", pady=(10, 5))
        self.employee_var = tk.StringVar()
        self.employee_combo = ttk.Combobox(content_frame, textvariable=self.employee_var, state='readonly', width=47)
        self.employee_combo.pack(anchor="w", fill="x", pady=(0, 15))

        # Fecha vencimiento
        tk.Label(content_frame, text="Fecha de Vencimiento (YYYY-MM-DD):", font=('Arial', 11, 'bold'), bg='white').pack(anchor="w", pady=(10, 5))
        self.due_date_entry = tk.Entry(content_frame, width=50, font=('Arial', 11))
        self.due_date_entry.pack(anchor="w", fill="x", pady=(0, 15))
        self.due_date_entry.insert(0, datetime.now().strftime("%Y-%m-%d"))

        # Nota: El estado no se elige al crear; se aplica por defecto 'por hacer'.

        # Botones
        btn_frame = tk.Frame(content_frame, bg='white')
        btn_frame.pack(anchor="center", pady=20)

        ttk.Button(btn_frame, text=" Crear Proyecto", command=self._create_project).pack(side="left", padx=10)
        ttk.Button(btn_frame, text=" Cancelar", command=self._cancel).pack(side="left", padx=10)

        # Footer
        footer_frame = tk.Frame(self, bg='white')
        footer_frame.pack(fill="x", padx=20, pady=20)
        ttk.Button(footer_frame, text=" Volver", command=self._go_back).pack(side="left", padx=5)
        ttk.Button(footer_frame, text=" Cerrar Sesión", command=self.controller.logout).pack(side="right", padx=5)

    def _load_employees(self):
        """Cargar lista de empleados."""
        self.employees = self.employee_service.get_all_employees()
        employee_names = [emp.get('username') for emp in self.employees]
        self.employee_combo['values'] = employee_names

    def _create_project(self):
        """Crear nuevo proyecto."""
        title = self.title_entry.get().strip()
        description = self.desc_entry.get().strip()
        employee_name = self.employee_var.get()
        due_date = self.due_date_entry.get().strip()
        
        if not title or not employee_name or not due_date:
            messagebox.showerror("Error", "Título, empleado y fecha de vencimiento son obligatorios.")
            return
        
        # Validar formato de fecha (YYYY-MM-DD)
        try:
            parsed_date = datetime.strptime(due_date, "%Y-%m-%d")
            # Validar que la fecha no sea en el pasado
            if parsed_date.date() < datetime.now().date():
                messagebox.showerror("Error", "La fecha de vencimiento no puede ser anterior a hoy.")
                return
        except ValueError:
            messagebox.showerror("Error", "Formato de fecha inválido. Use YYYY-MM-DD (ej: 2025-12-31).")
            return
        
        # Encontrar ID del empleado
        employee_id = None
        for emp in self.employees:
            if emp.get('username') == employee_name:
                employee_id = emp.get('employee_id')
                break
        
        if employee_id is None:
            messagebox.showerror("Error", "Empleado inválido.")
            return
        
        # Crear proyecto usando el servicio inyectado
        try:
            # project_service.create_project devuelve (bool, mensaje)
            # No exponemos estado al crear; se usa el valor por defecto 'por hacer'.
            success, msg = self.project_service.create_project(title=title, description=description, employee_id=employee_id, due_date=due_date)
            if success:
                messagebox.showinfo("Éxito", msg)
                self._go_back()
            else:
                messagebox.showerror("Error", msg)
        except Exception as e:
            logger.exception("Error creando proyecto")
            messagebox.showerror("Error", "No se pudo crear el proyecto. Revisa los datos e inténtalo de nuevo.")

    def _cancel(self):
        """Limpiar formulario."""
        self.title_entry.delete(0, tk.END)
        self.desc_entry.delete(0, tk.END)
        self.employee_var.set("")
        self.due_date_entry.delete(0, tk.END)
        self.due_date_entry.insert(0, datetime.now().strftime("%Y-%m-%d"))
        self.title_entry.focus()

    def _go_back(self):
        """Volver al AdminFrame."""
        self.controller.show_frame("AdminFrame")

    def tkraise(self):
        """Se ejecuta cuando el frame es visible."""
        super().tkraise()
        self._load_employees()
        self.title_entry.focus()
