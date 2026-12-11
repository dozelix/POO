import tkinter as tk
from tkinter import ttk, messagebox
from typing import Dict, Any
import logging

logger = logging.getLogger(__name__)


class EditDepartmentFrame(tk.Frame):
    """
    Frame para editar un departamento existente.
    """

    def __init__(self, parent, controller, services: Dict[str, Any]):
        super().__init__(parent)
        self.controller = controller
        
        # Inyección de servicios
        self.department_service = services.get('department')
        
        if not self.department_service:
            messagebox.showerror("Error", "Servicio de departamento no inyectado correctamente.")
            return
        
        # Variable de control
        self.current_dept_id = None
        
        self._create_ui()

    def _create_ui(self):
        """Crea la interfaz del frame."""
        # Header
        header = tk.Label(
            self,
            text="EDITAR DEPARTAMENTO",
            font=('Arial', 18, 'bold'),
            bg='#2c3e50',
            fg='white',
            pady=10
        )
        header.pack(fill="x")

        # Contenido
        content_frame = tk.Frame(self, bg='white')
        content_frame.pack(fill="both", expand=True, padx=40, pady=40)

        # Nombre del departamento
        tk.Label(content_frame, text="Nuevo Nombre:", font=('Arial', 11, 'bold'), bg='white').pack(anchor="w", pady=(10, 5))
        self.name_entry = tk.Entry(content_frame, width=50, font=('Arial', 11))
        self.name_entry.pack(anchor="w", fill="x", pady=(0, 30))
        self.name_entry.focus()

        # Botones
        btn_frame = tk.Frame(content_frame, bg='white')
        btn_frame.pack(anchor="center", pady=20)

        ttk.Button(btn_frame, text=" Guardar Cambios", command=self._update_department).pack(side="left", padx=10)
        ttk.Button(btn_frame, text=" Cancelar", command=self._cancel).pack(side="left", padx=10)

        # Footer
        footer_frame = tk.Frame(self, bg='white')
        footer_frame.pack(fill="x", padx=20, pady=20)
        ttk.Button(footer_frame, text=" Volver", command=self._go_back).pack(side="left", padx=5)
        ttk.Button(footer_frame, text=" Cerrar Sesión", command=self.controller.logout).pack(side="right", padx=5)

    def set_department(self, dept_id: int, dept_name: str):
        """Cargar el departamento a editar."""
        self.current_dept_id = dept_id
        self.name_entry.delete(0, tk.END)
        self.name_entry.insert(0, dept_name)
        self.name_entry.focus()

    def _update_department(self):
        """Actualizar departamento."""
        new_name = self.name_entry.get().strip()
        
        if not new_name:
            messagebox.showerror("Error", "El nombre del departamento es obligatorio.")
            return
        
        if self.current_dept_id is None:
            messagebox.showerror("Error", "No hay departamento seleccionado.")
            return
        
        success = self.department_service.update_department(self.current_dept_id, new_name)
        
        if success:
            messagebox.showinfo("Éxito", f"Departamento actualizado a '{new_name}'.")
            self._go_back()
        else:
            messagebox.showerror("Error", "No se pudo actualizar el departamento.")

    def _cancel(self):
        """Cancelar edición."""
        self._go_back()

    def _go_back(self):
        """Volver al AdminFrame."""
        self.controller.show_frame("AdminFrame")

    def tkraise(self):
        """Se ejecuta cuando el frame es visible."""
        super().tkraise()
