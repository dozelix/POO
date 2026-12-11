import tkinter as tk
from tkinter import ttk, messagebox
from frontend.common.ui import COLOR_HEADER, FONT_HEADER
from typing import Dict, Any
import logging

logger = logging.getLogger(__name__)


class CreateEmployeeFrame(tk.Frame):
    """
    Frame para crear nuevos empleados.
    Contiene campos para: usuario, departamento, contraseña, confirmar contraseña.
    """

    def __init__(self, parent, controller, services: Dict[str, Any]):
        super().__init__(parent)
        self.controller = controller
        
        # Inyección de servicios
        self.employee_service = services.get('employee')
        self.department_service = services.get('department')
        self.auth_service = services.get('auth')
        
        if not all([self.employee_service, self.department_service, self.auth_service]):
            messagebox.showerror("Error", "Servicios no inyectados correctamente.")
            return
        
        self._create_ui()

    def _create_ui(self):
        """Crea la interfaz del formulario."""
        # Header
        header = tk.Label(
            self,
            text="CREAR NUEVO EMPLEADO",
            font=FONT_HEADER,
            bg=COLOR_HEADER,
            fg='white',
            pady=10
        )
        header.pack(fill="x")

        # Contenedor principal
        main_frame = ttk.Frame(self, padding=20)
        main_frame.pack(fill="both", expand=True)

        # ============ USUARIO ============
        tk.Label(main_frame, text="👤 Usuario:", font=('Arial', 11, 'bold')).pack(anchor="w", pady=(10, 0))
        self.username_entry = ttk.Entry(main_frame, width=40, font=('Arial', 10))
        self.username_entry.pack(fill="x", pady=(5, 10))

        # ============ DEPARTAMENTO ============
        tk.Label(main_frame, text=" Departamento:", font=('Arial', 11, 'bold')).pack(anchor="w", pady=(10, 0))
        
        self.department_var = tk.StringVar()
        self.department_combo = ttk.Combobox(
            main_frame,
            textvariable=self.department_var,
            state="readonly",
            width=38,
            font=('Arial', 10)
        )
        self.department_combo.pack(fill="x", pady=(5, 10))
        self._load_departments()

        # ============ CONTRASEÑA ============
        tk.Label(main_frame, text=" Contraseña:", font=('Arial', 11, 'bold')).pack(anchor="w", pady=(10, 0))
        self.password_entry = ttk.Entry(main_frame, width=40, font=('Arial', 10), show="*")
        self.password_entry.pack(fill="x", pady=(5, 10))

        # ============ CONFIRMAR CONTRASEÑA ============
        tk.Label(main_frame, text=" Confirmar Contraseña:", font=('Arial', 11, 'bold')).pack(anchor="w", pady=(10, 0))
        self.password_confirm_entry = ttk.Entry(main_frame, width=40, font=('Arial', 10), show="*")
        self.password_confirm_entry.pack(fill="x", pady=(5, 20))

        # ============ VALIDACIONES ============
        validation_frame = ttk.LabelFrame(main_frame, text="✓ Requisitos de Contraseña", padding=10)
        validation_frame.pack(fill="x", pady=10)

        self.validation_labels = []
        requirements = [
            ("• Mínimo 8 caracteres", "min_length"),
            ("• Al menos una mayúscula (A-Z)", "uppercase"),
            ("• Al menos una minúscula (a-z)", "lowercase"),
            ("• Al menos un dígito (0-9)", "digit"),
            ("• Sin espacios en blanco", "no_spaces"),
        ]

        for req_text, req_key in requirements:
            lbl = tk.Label(validation_frame, text=req_text, font=('Arial', 9), fg="gray")
            lbl.pack(anchor="w", pady=2)
            self.validation_labels.append((lbl, req_key))

        # Vincular evento de escritura en contraseña
        self.password_entry.bind("<KeyRelease>", self._update_validation)

        # ============ BOTONES ============
        button_frame = tk.Frame(main_frame)
        button_frame.pack(fill="x", pady=20)

        ttk.Button(
            button_frame,
            text=" Crear Empleado",
            command=self._create_employee
        ).pack(side="left", padx=5)

        ttk.Button(
            button_frame,
            text=" Volver",
            command=lambda: self.controller.show_frame("AdminFrame")
        ).pack(side="left", padx=5)

        ttk.Button(
            button_frame,
            text=" Cerrar Sesión",
            command=self.controller.logout
        ).pack(side="right", padx=5)

    def _load_departments(self):
        """Cargar departamentos en el combobox."""
        try:
            departments = self.department_service.get_all_departments()
            dept_names = [d['name'] for d in departments]
            self.department_combo['values'] = dept_names
            
            if dept_names:
                self.department_combo.current(0)
        except Exception as e:
            messagebox.showerror("Error", "No se pudieron cargar los departamentos. Inténtalo de nuevo.")

    def _update_validation(self, event=None):
        """Actualizar validaciones en tiempo real."""
        password = self.password_entry.get()

        validations = {
            "min_length": len(password) >= 8,
            "uppercase": any(c.isupper() for c in password),
            "lowercase": any(c.islower() for c in password),
            "digit": any(c.isdigit() for c in password),
            "no_spaces": ' ' not in password,
        }

        for label, key in self.validation_labels:
            if validations[key]:
                label.config(fg="green", font=('Arial', 9, 'bold'))
            else:
                label.config(fg="red", font=('Arial', 9))

    def _create_employee(self):
        """Crear nuevo empleado."""
        username = self.username_entry.get().strip()
        department = self.department_var.get()
        password = self.password_entry.get()
        password_confirm = self.password_confirm_entry.get()

        # Validar campos vacíos
        if not all([username, department, password, password_confirm]):
            messagebox.showerror("Error", "Todos los campos son obligatorios.")
            return

        # Validar contraseñas coincidan
        if password != password_confirm:
            messagebox.showerror("Error", "Las contraseñas no coinciden.")
            return

        # Validar contraseña fuerte
        try:
            is_valid, msg = self.auth_service.validate_password(password)
            if not is_valid:
                messagebox.showerror("Contraseña Débil", msg)
                return
        except Exception as e:
            messagebox.showerror("Error", "No se pudo validar la contraseña. Inténtalo de nuevo.")
            return

        # Crear empleado: usar AuthService.register y asignar department_id
        try:
            # Buscar el id del departamento seleccionado
            dept_id = None
            departments = self.department_service.get_all_departments()
            for d in departments:
                if d.get('name') == department:
                    dept_id = d.get('department_id')
                    break

            success, msg = self.auth_service.register(username, password, department_id=dept_id)
            if success:
                messagebox.showinfo("Éxito", msg)

                # Limpiar campos
                self.username_entry.delete(0, tk.END)
                self.password_entry.delete(0, tk.END)
                self.password_confirm_entry.delete(0, tk.END)

                # Volver a AdminFrame
                self.controller.show_frame("AdminFrame")
            else:
                messagebox.showerror("Error al crear empleado", msg)

        except Exception as e:
            messagebox.showerror("Error", "No se pudo crear el empleado. Revisa los datos e inténtalo de nuevo.")

    def tkraise(self):
        """Actualizar datos al mostrar el frame."""
        self._load_departments()
        self._update_validation()
        super().tkraise()
