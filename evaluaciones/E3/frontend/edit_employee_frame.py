import tkinter as tk
from tkinter import ttk, messagebox
from typing import Dict, Any, Optional
import logging
import bcrypt
from backend.services.employee_service import EmployeeService
from backend.services.department_service import DepartmentService
from backend.services.auth_service import AuthService

logger = logging.getLogger(__name__)


class EditEmployeeFrame(tk.Frame):
    """
    Frame para editar empleado existente.
    Permite cambiar username, rol, departamento y contraseña.
    """

    def __init__(self, parent, controller, services: Dict[str, Any]):
        super().__init__(parent)
        self.controller = controller
        
        # Inyección de servicios
        self.employee_service: Optional[EmployeeService] = services.get('employee')
        self.department_service: Optional[DepartmentService] = services.get('department')
        self.auth_service: Optional[AuthService] = services.get('auth')
        
        if not all([self.employee_service, self.department_service, self.auth_service]):
            messagebox.showerror("Error", "Servicios no inyectados correctamente.")
            return
        
        # Variables de control
        self.current_employee_id = None
        self.current_employee_data = None
        self.departments = []
        
        self._create_ui()

    def _create_ui(self):
        """Crea la interfaz del frame."""
        # Header
        header = tk.Label(
            self,
            text="EDITAR EMPLEADO",
            font=('Arial', 18, 'bold'),
            bg='#2c3e50',
            fg='white',
            pady=10
        )
        header.pack(fill="x")

        # Contenido
        content_frame = tk.Frame(self, bg='white')
        content_frame.pack(fill="both", expand=True, padx=20, pady=20)

        # Username
        tk.Label(content_frame, text="Nombre de Usuario:", font=('Arial', 10, 'bold'), bg='white').pack(anchor="w", pady=(10, 5))
        self.username_entry = tk.Entry(content_frame, width=40, font=('Arial', 10))
        self.username_entry.pack(anchor="w", fill="x", pady=(0, 15))

        # Rol
        tk.Label(content_frame, text="Rol:", font=('Arial', 10, 'bold'), bg='white').pack(anchor="w", pady=(10, 5))
        self.rol_var = tk.StringVar()
        rol_combo = ttk.Combobox(content_frame, textvariable=self.rol_var, values=['admin', 'employee'], state='readonly', width=37)
        rol_combo.pack(anchor="w", fill="x", pady=(0, 15))

        # Departamento
        tk.Label(content_frame, text="Departamento:", font=('Arial', 10, 'bold'), bg='white').pack(anchor="w", pady=(10, 5))
        self.dept_var = tk.StringVar()
        self.dept_combo = ttk.Combobox(content_frame, textvariable=self.dept_var, state='readonly', width=37)
        self.dept_combo.pack(anchor="w", fill="x", pady=(0, 15))

        # Separador
        ttk.Separator(content_frame, orient='horizontal').pack(fill="x", pady=15)

        # Cambiar contraseña (checkbox)
        self.change_password_var = tk.BooleanVar(value=False)
        ttk.Checkbutton(
            content_frame,
            text="Cambiar Contraseña",
            variable=self.change_password_var,
            command=self._toggle_password_fields
        ).pack(anchor="w", pady=10)

        # Frame para campos de contraseña
        self.password_frame = tk.Frame(content_frame, bg='white')

        tk.Label(self.password_frame, text="Nueva Contraseña:", font=('Arial', 10, 'bold'), bg='white').pack(anchor="w", pady=(10, 5))
        self.password_entry = tk.Entry(self.password_frame, show="●", width=40, font=('Arial', 10))
        self.password_entry.pack(anchor="w", fill="x", pady=(0, 15))
        self.password_entry.bind('<KeyRelease>', lambda e: self._update_password_validation())

        tk.Label(self.password_frame, text="Confirmar Contraseña:", font=('Arial', 10, 'bold'), bg='white').pack(anchor="w", pady=(10, 5))
        self.password_confirm_entry = tk.Entry(self.password_frame, show="●", width=40, font=('Arial', 10))
        self.password_confirm_entry.pack(anchor="w", fill="x", pady=(0, 10))
        self.password_confirm_entry.bind('<KeyRelease>', lambda e: self._update_password_validation())

        # Validaciones de contraseña
        self.validations_frame = tk.Frame(self.password_frame, bg='white')
        self.validations_frame.pack(anchor="w", fill="x", pady=(0, 15))

        self.validation_labels = {}
        for i, (key, text) in enumerate([
            ('min_length', '• Mínimo 8 caracteres'),
            ('uppercase', '• Al menos una mayúscula (A-Z)'),
            ('lowercase', '• Al menos una minúscula (a-z)'),
            ('digit', '• Al menos un dígito (0-9)'),
            ('no_spaces', '• Sin espacios en blanco')
        ]):
            label = tk.Label(self.validations_frame, text=text, font=('Arial', 9), bg='white', fg='red')
            label.pack(anchor="w")
            self.validation_labels[key] = label

        # Botones
        btn_frame = tk.Frame(self, bg='white')
        btn_frame.pack(fill="x", padx=20, pady=20)

        ttk.Button(btn_frame, text=" Guardar Cambios", command=self._save_employee).pack(side="left", padx=5)
        ttk.Button(btn_frame, text=" Volver", command=self._go_back).pack(side="left", padx=5)
        ttk.Button(btn_frame, text=" Cerrar Sesión", command=self.controller.logout).pack(side="right", padx=5)

    def set_employee(self, employee_id: int):
        """Carga los datos del empleado a editar."""
        self.current_employee_id = employee_id
        employees = self.employee_service.get_all_employees()  # type: ignore
        
        for emp in employees:
            if emp.get('employee_id') == employee_id:
                self.current_employee_data = emp
                break
        
        if not self.current_employee_data:
            messagebox.showerror("Error", "No se pudo cargar el empleado.")
            self._go_back()
            return
        
        # Cargar departamentos
        self.departments = self.department_service.get_all_departments()  # type: ignore
        dept_names = [dept.get('name') for dept in self.departments]
        self.dept_combo['values'] = dept_names
        
        # Rellenar campos
        self.username_entry.delete(0, tk.END)
        self.username_entry.insert(0, self.current_employee_data.get('username', ''))
        
        self.rol_var.set(self.current_employee_data.get('rol', 'employee'))
        
        dept_id = self.current_employee_data.get('department_id')
        for dept in self.departments:
            if dept.get('department_id') == dept_id:
                self.dept_var.set(dept.get('name'))
                break

    def _toggle_password_fields(self):
        """Mostrar/ocultar campos de contraseña."""
        if self.change_password_var.get():
            self.password_frame.pack(anchor="w", fill="x", pady=10)
        else:
            self.password_frame.pack_forget()

    def _update_password_validation(self):
        """Actualizar validaciones de contraseña en tiempo real."""
        password = self.password_entry.get()
        
        validations = {
            'min_length': len(password) >= 8,
            'uppercase': any(c.isupper() for c in password),
            'lowercase': any(c.islower() for c in password),
            'digit': any(c.isdigit() for c in password),
            'no_spaces': ' ' not in password,
        }
        
        for key, is_valid in validations.items():
            color = 'green' if is_valid else 'red'
            self.validation_labels[key].configure(fg=color)

    def _save_employee(self):
        """Guardar cambios del empleado."""
        username = self.username_entry.get().strip()
        rol = self.rol_var.get()
        dept_name = self.dept_var.get()
        
        if not username or not rol or not dept_name:
            messagebox.showerror("Error", "Todos los campos son obligatorios.")
            return
        
        if self.current_employee_id is None:
            messagebox.showerror("Error", "No hay empleado seleccionado.")
            return
        
        # Encontrar ID del departamento
        dept_id = None
        for dept in self.departments:
            if dept.get('name') == dept_name:
                dept_id = dept.get('department_id')
                break
        
        if dept_id is None:
            messagebox.showerror("Error", "Departamento inválido.")
            return
        
        # Preparar datos a actualizar
        update_data = {
            'username': username,
            'rol': rol,
            'department_id': dept_id
        }
        
        # Validar y actualizar contraseña si se cambió
        if self.change_password_var.get():
            password = self.password_entry.get()
            password_confirm = self.password_confirm_entry.get()
            
            if not password or password != password_confirm:
                messagebox.showerror("Error", "Las contraseñas no coinciden.")
                return
            
            # Validar fuerza de contraseña
            is_valid, msg = self.auth_service.validate_password(password)
            if not is_valid:
                messagebox.showerror("Error", msg)
                return
            
            # Hash de contraseña con bcrypt
            password_hash = bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt()).decode('utf-8')
            update_data['password_hash'] = password_hash
        
        # Llamar al servicio para actualizar
        try:
            success = self.employee_service.update_employee(self.current_employee_id, **update_data)
            if success:
                messagebox.showinfo("Éxito", f"Empleado {username} actualizado correctamente.")
                self._go_back()
            else:
                messagebox.showerror("Error", "No se pudo actualizar el empleado.")
        except Exception as e:
            logger.exception("Error actualizando empleado")
            messagebox.showerror("Error", f"Error al actualizar: {str(e)}")

    def _go_back(self):
        """Volver al AdminFrame."""
        self.controller.show_frame("AdminFrame")

    def tkraise(self):
        """Se ejecuta cuando el frame es visible."""
        super().tkraise()
        # Opcional: recargar datos si es necesario
