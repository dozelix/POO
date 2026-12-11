import tkinter as tk
from tkinter import ttk, messagebox
from frontend.common.ui import BaseModalWindow
from backend.services.auth_service import AuthService
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from frontend.admin_frame import AdminFrame # Type Hinting para evitar dependencia circular


class CreateEmployeeWindow(BaseModalWindow):
    """Ventana modal para crear un nuevo empleado por el Administrador."""

    def __init__(self, parent, admin_frame: 'AdminFrame'):
        super().__init__(parent=parent, title=" Agregar Nuevo Empleado", geometry="450x600")
        self.admin_frame = admin_frame
        self.auth_service: AuthService = admin_frame.services['auth']

        self.create_widgets()

    def create_widgets(self):
        main_frame = ttk.Frame(self, padding="25 15 25 15")
        main_frame.pack(fill="both", expand=True)
        main_frame.grid_columnconfigure(0, weight=1)
        main_frame.grid_columnconfigure(1, weight=3)

        ttk.Label(main_frame, text="Registro de Nuevo Empleado",
                  style='Header.TLabel').grid(
            row=0, column=0, columnspan=2, sticky="ew", pady=(0, 20))

        row = 1
        
        # --- Usuario ---
        ttk.Label(main_frame, text="👤 Usuario:").grid(row=row, column=0, sticky="w", pady=5)
        self.username_entry = ttk.Entry(main_frame)
        self.username_entry.grid(row=row, column=1, sticky="ew", pady=5, padx=5)
        row += 1

        # --- Contraseña ---
        ttk.Label(main_frame, text=" Contraseña:").grid(row=row, column=0, sticky="w", pady=5)
        self.password_entry = ttk.Entry(main_frame, show="*")
        self.password_entry.grid(row=row, column=1, sticky="ew", pady=5, padx=5)
        row += 1

        # --- Confirmación ---
        ttk.Label(main_frame, text=" Confirmar Contraseña:").grid(row=row, column=0, sticky="w", pady=5)
        self.confirm_entry = ttk.Entry(main_frame, show="*")
        self.confirm_entry.grid(row=row, column=1, sticky="ew", pady=5, padx=5)
        row += 1

        # Password Criteria
        criteria_frame = ttk.LabelFrame(main_frame, text="🔑 Criterios de Seguridad de Contraseña", padding="15")
        criteria_frame.grid(row=row, column=0, columnspan=2, sticky="ew", pady=(10, 20))

        criteria_text = (
            "• Mínimo 8 caracteres\n"
            "• Incluir al menos una mayúscula y una minúscula\n"
            "• Incluir al menos un número\n"
            "• Incluir al menos un carácter especial (!@#$%^&*)\n"
            "• Evitar secuencias (abc, 123) o palabras comunes"
        )

        ttk.Label(criteria_frame, text=criteria_text, justify="left", style='Criteria.TLabel').pack(anchor="w")
        row += 1

        # Create Button
        ttk.Button(main_frame, text=" Crear Empleado", command=self.add_employee,
                   style='TButton').grid(row=row, column=0, columnspan=2, pady=20, sticky="ew", padx=30)

    def add_employee(self):
        username = self.username_entry.get().strip()
        password = self.password_entry.get()
        confirm = self.confirm_entry.get()

        if password != confirm:
            messagebox.showerror("Error", "Las contraseñas no coinciden.")
            return

        # Uso del servicio inyectado
        success, message = self.auth_service.register(username, password)
        
        if success:
            messagebox.showinfo("Éxito", message)
            self.admin_frame.load_employee_data() # Recarga la lista en el AdminPanel
            self.on_close()
        else:
            messagebox.showerror("Error de Registro", message)