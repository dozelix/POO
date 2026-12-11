"""
Módulo común para importaciones de UI y constantes compartidas.
"""

import tkinter as tk
from tkinter import ttk, messagebox
from typing import Any, Optional, Dict 

# Constantes de UI
PADDING_SMALL = 5
PADDING_MEDIUM = 10
PADDING_LARGE = 20

# Estilos comunes
FONT_TITLE = ('Arial', 20, 'bold')
FONT_NORMAL = ('Arial', 10)
FONT_BOLD = ('Arial', 10, 'bold')
FONT_HEADER = ('Arial', 18, 'bold')
COLOR_HEADER = '#2c3e50'
COLOR_SEARCH = '#ecf0f1'


class BaseModalWindow(tk.Toplevel):
    """Clase base para todas las ventanas modales."""

    def __init__(self, parent, title: str = "Modal", geometry: Optional[str] = None):
        super().__init__(parent)
        self.parent = parent
        self.title(title)
        self.resizable(False, False)

        if geometry:
            self.geometry(geometry)
            
        # Bloquea la interacción con la ventana principal mientras está abierto
        self.transient(parent)
        self.grab_set()
        self.protocol("WM_DELETE_WINDOW", self.on_close)

    def on_close(self):
        """Libera el bloqueo del grab_set() y cierra la ventana."""
        self.grab_release()
        self.destroy()

    def show_error(self, message: str):
        """Muestra un mensaje de error utilizando el messagebox de Tkinter."""
        messagebox.showerror(self.title(), message)

    def center_window(self):
        """Centra la ventana modal en la pantalla."""
        self.update_idletasks()
        width = self.winfo_width()
        height = self.winfo_height()
        x = (self.winfo_screenwidth() // 2) - (width // 2)
        y = (self.winfo_screenheight() // 2) - (height // 2)
        self.geometry(f'{width}x{height}+{x}+{y}')


class EmployeeEditBase(BaseModalWindow):
    """
    Clase base para ventanas de edición o visualización de un solo empleado.
    Requiere que EmployeeService sea inyectado.
    """
    def __init__(self, parent, employee_id: int, employee_service, title: str, geometry: str = "450x650"):
        super().__init__(parent=parent, title=title, geometry=geometry)
        self.employee_id = employee_id
        self.employee_service = employee_service 

        # Estilos específicos para edición de empleados
        self.style = ttk.Style(self)
        self.style.configure('TLabel', font=FONT_NORMAL)
        self.style.configure('TButton', font=FONT_BOLD, padding=8)
        self.style.configure('Success.TButton', background='#4CAF50', foreground='white')
        self.style.configure('TEntry', padding=5)
        self.style.configure('Criteria.TLabel', foreground='#555555')

        self.create_widgets()
        self.load_employee_data()

    def create_widgets(self):
        """Debe ser implementado por subclases para construir la interfaz."""
        raise NotImplementedError("Las subclases deben implementar create_widgets")

    def load_employee_data(self):
        """
        Carga los datos del empleado usando el servicio inyectado.
        Esto elimina el acoplamiento directo con la capa de Repositorio.
        """
        employee_data: Optional[Dict] = self.employee_service.get_employee_by_id(self.employee_id) 
        
        if employee_data:
            self.fill_form_data(employee_data)
        else:
            messagebox.showerror("Error de Carga", "No se pudo cargar la información del empleado. ID inválido.")
            self.on_close()

    def fill_form_data(self, employee_data: Dict[str, Any]):
        """Debe ser implementado por subclases para llenar el formulario."""
        raise NotImplementedError("Las subclases deben implementar fill_form_data")