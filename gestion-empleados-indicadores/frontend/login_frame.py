#Módulo de interfaz de login que maneja la presentación y eventos de UI.
import tkinter as tk
from tkinter import ttk, messagebox
from typing import Dict, Any


class LoginFrame(tk.Frame): 
    """
    Interfaz para la autenticación de usuarios.
    """

    def __init__(self, parent, controller, services: Dict[str, Any]): 
        super().__init__(parent)
        
        self.controller = controller
        self.auth_service = services.get('auth')
        
        self._init_ui() 

    def _init_ui(self):
        """Inicializa los elementos de la interfaz de usuario."""
        tk.Label(
            self,
            text="SISTEMA DE GESTIÓN DE EMPLEADOS",
            font=('Arial', 20, 'bold')
        ).pack(pady=40)

        self.login_frame = ttk.Frame(self, padding="30 30 30 30")
        self.login_frame.pack(pady=20)

        self._create_form()

    def _create_form(self):
        """Crea el formulario de login."""
        # Username
        ttk.Label(self.login_frame, text="👤 Usuario:").grid(row=0, column=0, sticky="w", pady=10)
        self.username_entry = ttk.Entry(self.login_frame, width=30)
        self.username_entry.grid(row=0, column=1, padx=10)

        # Password
        ttk.Label(self.login_frame, text=" Contraseña:").grid(row=1, column=0, sticky="w", pady=10)
        self.password_entry = ttk.Entry(self.login_frame, show="*", width=30)
        self.password_entry.grid(row=1, column=1, padx=10)

        # Login Button
        ttk.Button(self.login_frame, text=" Iniciar Sesión", command=self.login).grid(
            row=2, column=0, columnspan=2, pady=20
        )

    def login(self):
        username = self.username_entry.get().strip()
        password = self.password_entry.get()

        if not username or not password:
            messagebox.showerror("Error de Login", "Debe ingresar usuario y contraseña.")
            return

        try:
            # 3. USO DEL SERVICIO INYECTADO
            user_data = self.auth_service.authenticate(username, password)

            if user_data:
                self._set_session_data(user_data)
                self._show_welcome_message(user_data['username'], user_data.get('rol'))
                self._redirect_by_role(user_data.get('rol'))
            else:
                messagebox.showerror("Error de Login", "Usuario o contraseña incorrectos.")

        except ValueError as e:
            messagebox.showerror("Error de Validación", "Revisa los datos ingresados e inténtalo de nuevo.")

        except Exception as e:
            messagebox.showerror("Error", "Ocurrió un error inesperado. Inténtalo de nuevo.")

    def _set_session_data(self, user_data: dict):
        self.controller.current_user_id = user_data['id']
        self.controller.current_username = user_data['username']
        self.controller.current_user_rol = user_data.get('rol')

    def _show_welcome_message(self, username: str, role: str):
        messagebox.showinfo("", f"Bienvenido {username} ({role})")


    def _redirect_by_role(self, role: str):
        if role == 'admin':
            self.controller.show_frame("AdminFrame")
        else:
            self.controller.show_frame("EmployeeFrame")

    def on_show(self):
        """Llamado cuando el frame se muestra. Limpia los campos de credenciales."""
        try:
            self.clear_credentials()
        except Exception:
            # En caso de que los widgets no existan aún (defensa), ignorar
            pass

    def clear_credentials(self):
        """Borra los campos de usuario y contraseña y pone el foco en el usuario."""
        try:
            self.username_entry.delete(0, 'end')
            self.password_entry.delete(0, 'end')
            self.username_entry.focus_set()
        except Exception:
            # defensiva: si los widgets no existen, no hacer nada
            pass