import tkinter
from tkinter import ttk, messagebox
from typing import Dict, Any, Optional

# 🚨 CORRECCIÓN: Eliminamos importaciones directas a CRUD
# from database.repositories.crud_employee import update_employee, get_employee_by_id

# Asumimos que BaseModalWindow y los estilos se importan desde aquí
from frontend.common.ui import BaseModalWindow 

# 🚨 Nueva Base (si no existe EmployeeEditBase, usamos BaseModalWindow)
class UpdateEmployeeWindow(BaseModalWindow): 
    """Ventana modal para editar la información de un empleado por el Administrador."""

    def __init__(self, parent, controller, services: Dict[str, Any], employee_id: int): # 🚨 Recibir services
        # 1. Inyección de Dependencias
        self.controller = controller
        self.employee_id = employee_id
        self.employee_service = services.get('employee') # 🚨 OBTENER EL SERVICIO
        
        # Inicializar la ventana modal
        super().__init__(
            parent=parent,
            title=f" Editar Empleado (ID: {employee_id})",
            geometry="450x380"
        )
        
        # Estilos específicos
        self.style = ttk.Style(self)
        self.style.configure('Header.TLabel', font=('Arial', 14, 'bold'), foreground='#0052A3')
        self.style.configure('Success.TButton', background='#4CAF50', foreground='white', font=('Arial', 10, 'bold'))

        self.create_widgets()
        self.load_data()
        self.center_window() # Asumiendo que BaseModalWindow tiene center_window

    def create_widgets(self):
        self.main_frame = ttk.Frame(self, padding="25")
        self.main_frame.pack(fill="both", expand=True)
        self.main_frame.columnconfigure(1, weight=1)

        ttk.Label(self.main_frame, text=f"Actualizar Empleado (ID: {self.employee_id})",
                  style='Header.TLabel').grid(row=0, column=0, columnspan=2, pady=(0, 20))

        # Sección de Datos Principales
        row = 1
        frame_user = ttk.LabelFrame(self.main_frame, text="Datos Principales", padding="10")
        frame_user.grid(row=row, column=0, columnspan=2, sticky="ew", pady=10)
        frame_user.columnconfigure(1, weight=1)
        
        ttk.Label(frame_user, text="👤 Usuario:").grid(row=0, column=0, sticky="w", pady=5)
        self.username_entry = ttk.Entry(frame_user, width=30)
        self.username_entry.grid(row=0, column=1, sticky="ew", pady=5, padx=5)
        
        row += 1
        
        # Sección de Rol y Departamento
        frame_details = ttk.LabelFrame(self.main_frame, text="Detalles de Administración", padding="10")
        frame_details.grid(row=row, column=0, columnspan=2, sticky="ew", pady=10)
        frame_details.columnconfigure(1, weight=1)
        
        # Rol (Asumimos que el Admin puede cambiar el rol)
        ttk.Label(frame_details, text="🛡️ Rol:").grid(row=0, column=0, sticky="w", pady=5)
        self.rol_var = tkinter.StringVar(frame_details)
        self.rol_combobox = ttk.Combobox(
            frame_details, 
            textvariable=self.rol_var, 
            values=['employee', 'admin'], 
            state="readonly",
            width=27
        )
        self.rol_combobox.grid(row=0, column=1, sticky="ew", pady=5, padx=5)

        # Departamento (Se necesitaría DepartmentService para la lista, se omite por simplicidad aquí)
        # 🚨 NOTA: Se ha omitido la lista de departamentos por no tener el DepartmentService inyectado aún,
        # pero la lógica de actualización permite el campo 'department_id'.
        
        row += 1

        # Sección de Contraseña
        frame_pass = ttk.LabelFrame(self.main_frame, text="Cambiar Contraseña (Opcional)", padding="10")
        frame_pass.grid(row=row, column=0, columnspan=2, sticky="ew", pady=10)
        frame_pass.columnconfigure(1, weight=1)
        
        ttk.Label(frame_pass, text="🔑 Contraseña:").grid(row=0, column=0, sticky="w", pady=5)
        self.password_entry = ttk.Entry(frame_pass, show="*")
        self.password_entry.grid(row=0, column=1, sticky="ew", pady=5, padx=5)
        
        ttk.Label(frame_pass, text=" Confirmar:").grid(row=1, column=0, sticky="w", pady=5)
        self.confirm_entry = ttk.Entry(frame_pass, show="*")
        self.confirm_entry.grid(row=1, column=1, sticky="ew", pady=5, padx=5)
        
        row += 1

        # Botón de Actualización
        ttk.Button(self.main_frame, text=" Guardar Cambios", command=self.validate_and_update,
                   style='Success.TButton').grid(row=row, column=0, columnspan=2, pady=20, sticky="ew", padx=30)

    def load_data(self):
        """Carga los datos del empleado usando el EmployeeService."""
        # 🚨 USO DEL SERVICE: Obtener datos
        employee = self.employee_service.get_employee_by_id(self.employee_id) 
        
        if employee:
            self.username_entry.insert(0, employee.get('username', 'N/A'))
            # Seleccionar el rol actual
            current_rol = employee.get('rol', 'employee')
            self.rol_combobox.set(current_rol)
        else:
            messagebox.showerror("Error", "No se pudo cargar la información del empleado.")
            self.on_close()

    def validate_and_update(self):
        """Valida y actualiza los datos del empleado usando el EmployeeService."""
        username = self.username_entry.get().strip()
        password = self.password_entry.get().strip()
        confirm = self.confirm_entry.get().strip()
        rol = self.rol_var.get()

        if not username:
            messagebox.showerror("Error", "El nombre de usuario no puede estar vacío.")
            return

        # 1. Validación de Contraseña (Solo si se está intentando cambiar)
        if password or confirm:
            if password != confirm:
                messagebox.showerror("Error", "Las contraseñas no coinciden.")
                return
            
            # Se asume que el servicio hará la validación de complejidad/longitud.
            if len(password) < 8:
                 messagebox.showerror("Error", "La contraseña debe tener al menos 8 caracteres (mínimo 8).")
                 return
        
        # 2. Construcción de los argumentos para el servicio
        update_kwargs = {
            'username': username,
            'rol': rol
        }
        if password:
            # El servicio se encargará de hashear la contraseña
            update_kwargs['password'] = password 
        
        # 3. Delegación a la Capa de Servicios
        try:
            # 🚨 USO DEL SERVICE: Actualizar datos
            success = self.employee_service.update_employee_data(self.employee_id, **update_kwargs) 
            
            if success:
                messagebox.showinfo("Éxito", "Empleado actualizado correctamente.")
                
                # Recargar datos del AdminFrame si está visible
                admin_frame = self.controller.frames.get('AdminFrame')
                if admin_frame and hasattr(admin_frame, 'load_employee_data'):
                     admin_frame.load_employee_data()
                     
                self.on_close()
            else:
                messagebox.showerror("Error", "No se pudo actualizar el empleado (posiblemente nombre de usuario duplicado).")
        except Exception as e:
            messagebox.showerror("Error", f"Error inesperado al actualizar: {str(e)}")

    def on_close(self):
        """Cierra la ventana modal."""
        self.grab_release()
        self.destroy()