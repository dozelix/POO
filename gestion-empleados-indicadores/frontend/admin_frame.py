import tkinter as tk
from tkinter import ttk, messagebox, simpledialog
from frontend.common.ui import COLOR_HEADER, COLOR_SEARCH, FONT_HEADER
from frontend.project_details_window import ProjectDetailsWindow
from typing import Dict, Any, List, Tuple
import logging

logger = logging.getLogger(__name__)


class AdminFrame(tk.Frame):
    """
    Panel principal para el administrador.
    Contiene 3 CRUDs: Empleados, Departamentos y Proyectos.
    Incluye búsqueda en tiempo real para cada pestaña.
    """

    def __init__(self, parent, controller, services: Dict[str, Any]):
        super().__init__(parent)
        self.controller = controller
        
        # Inyección de servicios
        self.employee_service = services.get('employee')
        self.department_service = services.get('department')
        self.project_service = services.get('project')
        
        if not all([self.employee_service, self.department_service, self.project_service]):
            messagebox.showerror("Error", "Servicios no inyectados correctamente.")
            return
        
        # Datos completos para filtrado
        self.employees_full_data: List[Dict] = []
        self.departments_full_data: List[Dict] = []
        self.projects_full_data: List[Tuple] = []
        
        self._create_ui()

    def _create_ui(self):
        """Crea la interfaz con pestañas (Notebook)."""
        # Header
        header = tk.Label(
            self,
            text="PANEL DE ADMINISTRACIÓN",
            font=FONT_HEADER,
            bg=COLOR_HEADER,
            fg='white',
            pady=10
        )
        header.pack(fill="x")

        # Notebook (Tabs)
        notebook = ttk.Notebook(self)
        notebook.pack(fill="both", expand=True, padx=10, pady=10)

        # Crear pestañas
        self.employees_tab = tk.Frame(notebook)
        self.departments_tab = tk.Frame(notebook)
        self.projects_tab = tk.Frame(notebook)

        notebook.add(self.employees_tab, text="Empleados")
        notebook.add(self.departments_tab, text="Departamentos")
        notebook.add(self.projects_tab, text="Proyectos")

        # Inicializar cada pestaña
        self._setup_employees_tab()
        self._setup_departments_tab()
        self._setup_projects_tab()

        # Footer
        footer_frame = tk.Frame(self)
        footer_frame.pack(fill="x", pady=10)
        ttk.Button(footer_frame, text="Cerrar Sesión", command=self.controller.logout).pack(side="right", padx=10)

    # ============================================
    # PESTAÑA 1: EMPLEADOS
    # ============================================

    def _setup_employees_tab(self):
        """Configurar el CRUD de Empleados."""
        # Barra de búsqueda
        search_frame = tk.Frame(self.employees_tab, bg=COLOR_SEARCH, height=45)
        search_frame.pack(fill="x", padx=10, pady=10)
        search_frame.pack_propagate(False)

        tk.Label(search_frame, text=" Buscar empleado:", font=('Arial', 10, 'bold'), bg=COLOR_SEARCH).pack(side="left", padx=5, pady=5)
        
        self.employees_search = tk.StringVar()
        self.employees_search.trace('w', lambda *args: self._filter_employees())
        
        search_entry = tk.Entry(search_frame, textvariable=self.employees_search, width=30, font=('Arial', 10), relief=tk.FLAT, bg='white')
        search_entry.pack(side="left", padx=5, pady=5, ipady=5)
        
        ttk.Button(search_frame, text=" Limpiar", command=lambda: self.employees_search.set("")).pack(side="left", padx=5)

        # Botones de acción
        btn_frame = tk.Frame(self.employees_tab)
        btn_frame.pack(fill="x", padx=10, pady=10)

        ttk.Button(btn_frame, text=" Crear Empleado", command=self._create_employee_dialog).pack(side="left", padx=5)
        ttk.Button(btn_frame, text=" Ver Empleado", command=self._view_employee).pack(side="left", padx=5)
        ttk.Button(btn_frame, text=" Editar", command=self._edit_employee_dialog).pack(side="left", padx=5)
        ttk.Button(btn_frame, text=" Eliminar", command=self._delete_employee_dialog).pack(side="left", padx=5)
        ttk.Button(btn_frame, text=" Refrescar", command=self._load_employees).pack(side="left", padx=5)

        # Tabla de empleados
        tree_frame = tk.Frame(self.employees_tab)
        tree_frame.pack(fill="both", expand=True, padx=10, pady=10)

        scrollbar = ttk.Scrollbar(tree_frame)
        scrollbar.pack(side="right", fill="y")

        self.employees_tree = ttk.Treeview(
            tree_frame,
            columns=("ID", "Usuario", "Rol", "Departamento"),
            show="headings",
            yscrollcommand=scrollbar.set,
            height=15
        )
        self.employees_tree.pack(fill="both", expand=True)
        scrollbar.config(command=self.employees_tree.yview)

        # Configurar columnas
        self.employees_tree.heading("ID", text="ID")
        self.employees_tree.heading("Usuario", text="Usuario")
        self.employees_tree.heading("Rol", text="Rol")
        self.employees_tree.heading("Departamento", text="Departamento")

        self.employees_tree.column("ID", width=50)
        self.employees_tree.column("Usuario", width=150)
        self.employees_tree.column("Rol", width=100)
        self.employees_tree.column("Departamento", width=150)

        self._load_employees()

    def _load_employees(self):
        """Cargar empleados en la tabla."""
        self.employees_tree.delete(*self.employees_tree.get_children())
        self.employees_full_data = self.employee_service.get_all_employees()

        for emp in self.employees_full_data:
            self.employees_tree.insert('', 'end', values=(
                emp.get('employee_id'),
                emp.get('username'),
                emp.get('rol'),
                emp.get('department_id', 'N/A')
            ))

    def _filter_employees(self):
        """Filtrar empleados en tiempo real."""
        search_term = self.employees_search.get().lower()
        self.employees_tree.delete(*self.employees_tree.get_children())
        
        for emp in self.employees_full_data:
            username = emp.get('username', '').lower()
            rol = emp.get('rol', '').lower()
            dept = str(emp.get('department_id', '')).lower()
            
            if search_term in username or search_term in rol or search_term in dept:
                self.employees_tree.insert('', 'end', values=(
                    emp.get('employee_id'),
                    emp.get('username'),
                    emp.get('rol'),
                    emp.get('department_id', 'N/A')
                ))

    def _create_employee_dialog(self):
        """Navegar a CreateEmployeeFrame para crear nuevo empleado."""
        self.controller.show_frame("CreateEmployeeFrame")

    def _edit_employee_dialog(self):
        """Diálogo para editar empleado seleccionado."""
        selected = self.employees_tree.focus()
        if not selected:
            messagebox.showerror("Error", "Seleccione un empleado.")
            return

        emp_id = self.employees_tree.item(selected, 'values')[0]
        emp_data = self.employee_service.get_employee_by_id(emp_id)
        
        if not emp_data:
            messagebox.showerror("Error", "No se pudo cargar el empleado.")
            return

        # Crear ventana emergente
        edit_window = tk.Toplevel(self)
        edit_window.title(f"Editar Empleado - {emp_data['username']}")
        edit_window.geometry("500x650")
        edit_window.resizable(False, False)

        # Canvas con scroll
        canvas = tk.Canvas(edit_window, bg='white')
        scrollbar = ttk.Scrollbar(edit_window, orient="vertical", command=canvas.yview)
        scrollable_frame = tk.Frame(canvas, bg='white')
        
        scrollable_frame.bind(
            "<Configure>",
            lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
        )
        
        canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)
        
        canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        # Username
        tk.Label(scrollable_frame, text="Nombre de Usuario:", font=('Arial', 10, 'bold'), bg='white').pack(anchor="w", padx=20, pady=(20, 5))
        username_var = tk.StringVar(value=emp_data['username'])
        username_entry = tk.Entry(scrollable_frame, textvariable=username_var, width=40, font=('Arial', 10))
        username_entry.pack(anchor="w", padx=20, fill="x", pady=(0, 15))

        # Rol
        tk.Label(scrollable_frame, text="Rol:", font=('Arial', 10, 'bold'), bg='white').pack(anchor="w", padx=20, pady=(10, 5))
        rol_var = tk.StringVar(value=emp_data['rol'])
        rol_combo = ttk.Combobox(scrollable_frame, textvariable=rol_var, values=['admin', 'employee'], state='readonly', width=40)
        rol_combo.pack(anchor="w", padx=20, fill="x", pady=(0, 15))

        # Departamento
        tk.Label(scrollable_frame, text="Departamento:", font=('Arial', 10, 'bold'), bg='white').pack(anchor="w", padx=20, pady=(10, 5))
        dept_var = tk.StringVar()
        dept_combo = ttk.Combobox(scrollable_frame, textvariable=dept_var, state='readonly', width=40)
        
        # Cargar departamentos
        # department_service expone get_all_departments()
        departments = self.department_service.get_all_departments()
        dept_names = [d['name'] for d in departments]
        dept_combo['values'] = dept_names
        
        # Set current department
        if emp_data['department_id']:
            current_dept = next((d for d in departments if d['department_id'] == emp_data['department_id']), None)
            if current_dept:
                dept_var.set(current_dept['name'])
        
        dept_combo.pack(anchor="w", padx=20, fill="x", pady=(0, 15))

        # Separador
        ttk.Separator(scrollable_frame, orient='horizontal').pack(fill="x", padx=20, pady=15)

        # Cambiar Contraseña (Checkbox)
        change_pwd_var = tk.BooleanVar(value=False)
        change_pwd_cb = ttk.Checkbutton(
            scrollable_frame,
            text="Cambiar Contraseña",
            variable=change_pwd_var,
            command=lambda: self._toggle_password_fields(scrollable_frame, change_pwd_var, pwd_frame)
        )
        change_pwd_cb.pack(anchor="w", padx=20, pady=(10, 15))

        # Frame para campos de contraseña (oculto por defecto)
        pwd_frame = tk.Frame(scrollable_frame, bg='#f0f0f0', relief='sunken', bd=1)
        pwd_frame.pack(anchor="w", padx=20, fill="x", pady=(0, 15))
        pwd_frame.pack_forget()

        tk.Label(pwd_frame, text="Nueva Contraseña:", font=('Arial', 10, 'bold'), bg='#f0f0f0').pack(anchor="w", padx=10, pady=(10, 5))
        pwd1_var = tk.StringVar()
        pwd1_entry = tk.Entry(pwd_frame, textvariable=pwd1_var, show="●", width=40, font=('Arial', 10))
        pwd1_entry.pack(anchor="w", padx=10, fill="x", pady=(0, 10))

        tk.Label(pwd_frame, text="Confirmar Contraseña:", font=('Arial', 10, 'bold'), bg='#f0f0f0').pack(anchor="w", padx=10, pady=(0, 5))
        pwd2_var = tk.StringVar()
        pwd2_entry = tk.Entry(pwd_frame, textvariable=pwd2_var, show="●", width=40, font=('Arial', 10))
        pwd2_entry.pack(anchor="w", padx=10, fill="x", pady=(0, 10))

        # Botones
        btn_frame = tk.Frame(scrollable_frame, bg='white')
        btn_frame.pack(fill="x", padx=20, pady=(20, 20))

        def save_changes():
            new_username = username_var.get().strip()
            new_rol = rol_var.get()
            new_dept_name = dept_var.get()
            new_dept_id = None
            
            # Validar username no vacío
            if not new_username:
                messagebox.showerror("Error", "El nombre de usuario no puede estar vacío.")
                return
            
            # Construir cambios
            updates = {
                'username': new_username,
                'rol': new_rol,
                'department_id': new_dept_id
            }
            
            if new_dept_name:
                dept = next((d for d in departments if d['name'] == new_dept_name), None)
                updates['department_id'] = dept['department_id'] if dept else None
            
            # Cambiar contraseña si se seleccionó
            if change_pwd_var.get():
                pwd1 = pwd1_var.get()
                pwd2 = pwd2_var.get()
                
                if not pwd1 or not pwd2:
                    messagebox.showerror("Error", "Ingrese la nueva contraseña en ambos campos.")
                    return
                
                if pwd1 != pwd2:
                    messagebox.showerror("Error", "Las contraseñas no coinciden.")
                    return
                
                if len(pwd1) < 6:
                    messagebox.showerror("Error", "La contraseña debe tener al menos 6 caracteres.")
                    return
                
                # Hash de la contraseña
                import bcrypt
                pwd_hash = bcrypt.hashpw(pwd1.encode(), bcrypt.gensalt()).decode()
                updates['password'] = pwd_hash
            
            if self.employee_service.update_employee(emp_id, **updates):
                messagebox.showinfo("Éxito", "Empleado actualizado correctamente.")
                self._load_employees()
                edit_window.destroy()
            else:
                messagebox.showerror("Error", "No se pudo actualizar el empleado.")

        ttk.Button(btn_frame, text="Guardar", command=save_changes).pack(side="left", padx=5)
        ttk.Button(btn_frame, text="Cancelar", command=edit_window.destroy).pack(side="left", padx=5)

    def _toggle_password_fields(self, parent, var, pwd_frame):
        """Mostrar/ocultar campos de contraseña."""
        if var.get():
            pwd_frame.pack(anchor="w", fill="x", pady=(0, 15))
        else:
            pwd_frame.pack_forget()

    def _delete_employee_dialog(self):
        """Diálogo para eliminar empleado."""
        selected = self.employees_tree.focus()
        if not selected:
            messagebox.showerror("Error", "Seleccione un empleado.")
            return

        emp_id = self.employees_tree.item(selected, 'values')[0]
        username = self.employees_tree.item(selected, 'values')[1]

        if messagebox.askyesno("Confirmar", f"¿Eliminar a {username}?"):
            success = self.employee_service.delete_employee(emp_id)
            if success:
                messagebox.showinfo("Éxito", "Empleado eliminado.")
                self._load_employees()
            else:
                messagebox.showerror("Error", "No se pudo eliminar el empleado.")

    def _view_employee(self):
        """Permite al administrador abrir la vista de empleado seleccionada (modo 'ver como').

        Guarda la sesión actual del admin en el controlador para poder volver.
        Luego establece la sesión a la del empleado seleccionado y navega a EmployeeFrame.
        """
        selected = self.employees_tree.focus()
        if not selected:
            messagebox.showerror("Error", "Seleccione un empleado.")
            return

        emp_values = self.employees_tree.item(selected, 'values')
        emp_id = emp_values[0]
        emp_username = emp_values[1]
        emp_rol = emp_values[2]

        # Guardar sesión actual del admin
        try:
            self.controller._admin_impersonation = {
                'user_id': self.controller.current_user_id,
                'username': self.controller.current_username,
                'rol': self.controller.current_user_rol
            }
        except Exception:
            self.controller._admin_impersonation = None

        # Establecer sesión del empleado seleccionado
        self.controller.current_user_id = int(emp_id)
        self.controller.current_username = emp_username
        self.controller.current_user_rol = emp_rol

        # Navegar a EmployeeFrame
        self.controller.show_frame("EmployeeFrame")

    # ============================================
    # PESTAÑA 2: DEPARTAMENTOS
    # ============================================

    def _setup_departments_tab(self):
        """Configurar el CRUD de Departamentos."""
        # Barra de búsqueda
        search_frame = tk.Frame(self.departments_tab, bg=COLOR_SEARCH, height=45)
        search_frame.pack(fill="x", padx=10, pady=10)
        search_frame.pack_propagate(False)

        tk.Label(search_frame, text=" Buscar departamento:", font=('Arial', 10, 'bold'), bg=COLOR_SEARCH).pack(side="left", padx=5, pady=5)
        
        self.departments_search = tk.StringVar()
        self.departments_search.trace('w', lambda *args: self._filter_departments())
        
        search_entry = tk.Entry(search_frame, textvariable=self.departments_search, width=30, font=('Arial', 10), relief=tk.FLAT, bg='white')
        search_entry.pack(side="left", padx=5, pady=5, ipady=5)
        
        ttk.Button(search_frame, text=" Limpiar", command=lambda: self.departments_search.set("")).pack(side="left", padx=5)

        # Botones de acción
        btn_frame = tk.Frame(self.departments_tab)
        btn_frame.pack(fill="x", padx=10, pady=10)

        ttk.Button(btn_frame, text=" Crear Departamento", command=self._create_department_dialog).pack(side="left", padx=5)
        ttk.Button(btn_frame, text=" Editar", command=self._edit_department_dialog).pack(side="left", padx=5)
        ttk.Button(btn_frame, text=" Eliminar", command=self._delete_department_dialog).pack(side="left", padx=5)
        ttk.Button(btn_frame, text=" Refrescar", command=self._load_departments).pack(side="left", padx=5)

        # Tabla de departamentos
        tree_frame = tk.Frame(self.departments_tab)
        tree_frame.pack(fill="both", expand=True, padx=10, pady=10)

        scrollbar = ttk.Scrollbar(tree_frame)
        scrollbar.pack(side="right", fill="y")

        self.departments_tree = ttk.Treeview(
            tree_frame,
            columns=("ID", "Nombre"),
            show="headings",
            yscrollcommand=scrollbar.set,
            height=15
        )
        self.departments_tree.pack(fill="both", expand=True)
        scrollbar.config(command=self.departments_tree.yview)

        # Configurar columnas
        self.departments_tree.heading("ID", text="ID")
        self.departments_tree.heading("Nombre", text="Nombre")

        self.departments_tree.column("ID", width=50)
        self.departments_tree.column("Nombre", width=300)

        self._load_departments()

    def _load_departments(self):
        """Cargar departamentos en la tabla."""
        self.departments_tree.delete(*self.departments_tree.get_children())
        self.departments_full_data = self.department_service.get_all_departments()

        for dept in self.departments_full_data:
            self.departments_tree.insert('', 'end', values=(
                dept.get('department_id'),
                dept.get('name')
            ))

    def _filter_departments(self):
        """Filtrar departamentos en tiempo real."""
        search_term = self.departments_search.get().lower()
        self.departments_tree.delete(*self.departments_tree.get_children())
        
        for dept in self.departments_full_data:
            name = dept.get('name', '').lower()
            
            if search_term in name:
                self.departments_tree.insert('', 'end', values=(
                    dept.get('department_id'),
                    dept.get('name')
                ))

    def _create_department_dialog(self):
        """Diálogo para crear nuevo departamento."""
        name = simpledialog.askstring("Crear Departamento", "Ingrese el nombre:")
        if not name:
            return

        success = self.department_service.create_department(name)
        if success:
            messagebox.showinfo("Éxito", "Departamento creado.")
            self._load_departments()
        else:
            messagebox.showerror("Error", "No se pudo crear el departamento.")

    def _edit_department_dialog(self):
        """Diálogo para editar departamento seleccionado."""
        selected = self.departments_tree.focus()
        if not selected:
            messagebox.showerror("Error", "Seleccione un departamento.")
            return

        dept_id = self.departments_tree.item(selected, 'values')[0]
        new_name = simpledialog.askstring("Editar Departamento", "Nuevo nombre:")
        if not new_name:
            return

        success = self.department_service.update_department(dept_id, new_name)
        if success:
            messagebox.showinfo("Éxito", "Departamento actualizado.")
            self._load_departments()
        else:
            messagebox.showerror("Error", "No se pudo actualizar el departamento.")

    def _delete_department_dialog(self):
        """Diálogo para eliminar departamento."""
        selected = self.departments_tree.focus()
        if not selected:
            messagebox.showerror("Error", "Seleccione un departamento.")
            return

        dept_id = self.departments_tree.item(selected, 'values')[0]
        dept_name = self.departments_tree.item(selected, 'values')[1]

        if messagebox.askyesno("Confirmar", f"¿Eliminar departamento '{dept_name}'?"):
            success = self.department_service.delete_department(dept_id)
            if success:
                messagebox.showinfo("Éxito", "Departamento eliminado.")
                self._load_departments()
            else:
                messagebox.showerror("Error", "No se puede eliminar. Hay empleados asignados.")

    # ============================================
    # PESTAÑA 3: PROYECTOS
    # ============================================

    def _setup_projects_tab(self):
        """Configurar el CRUD de Proyectos."""
        # Barra de búsqueda
        search_frame = tk.Frame(self.projects_tab, bg=COLOR_SEARCH, height=45)
        search_frame.pack(fill="x", padx=10, pady=10)
        search_frame.pack_propagate(False)

        tk.Label(search_frame, text=" Buscar proyecto:", font=('Arial', 10, 'bold'), bg=COLOR_SEARCH).pack(side="left", padx=5, pady=5)
        
        self.projects_search = tk.StringVar()
        self.projects_search.trace('w', lambda *args: self._filter_projects())
        
        search_entry = tk.Entry(search_frame, textvariable=self.projects_search, width=30, font=('Arial', 10), relief=tk.FLAT, bg='white')
        search_entry.pack(side="left", padx=5, pady=5, ipady=5)
        
        ttk.Button(search_frame, text=" Limpiar", command=lambda: self.projects_search.set("")).pack(side="left", padx=5)

        # Botones de acción
        btn_frame = tk.Frame(self.projects_tab)
        btn_frame.pack(fill="x", padx=10, pady=10)

        ttk.Button(btn_frame, text=" Crear Proyecto", command=self._create_project_dialog).pack(side="left", padx=5)
        ttk.Button(btn_frame, text=" Editar", command=self._edit_project_dialog).pack(side="left", padx=5)
        ttk.Button(btn_frame, text=" Eliminar", command=self._delete_project_dialog).pack(side="left", padx=5)
        ttk.Button(btn_frame, text=" Ver detalles", command=self._view_project_details).pack(side="left", padx=5)
        ttk.Button(btn_frame, text=" Refrescar", command=self._load_projects).pack(side="left", padx=5)

        # Tabla de proyectos
        tree_frame = tk.Frame(self.projects_tab)
        tree_frame.pack(fill="both", expand=True, padx=10, pady=10)

        scrollbar = ttk.Scrollbar(tree_frame)
        scrollbar.pack(side="right", fill="y")

        self.projects_tree = ttk.Treeview(
            tree_frame,
            columns=("ID", "Título", "Descripción", "Empleados", "Estado", "Fecha Vencimiento"),
            show="headings",
            yscrollcommand=scrollbar.set,
            height=15
        )
        self.projects_tree.pack(fill="both", expand=True)
        scrollbar.config(command=self.projects_tree.yview)

        # Configurar columnas
        self.projects_tree.heading("ID", text="ID")
        self.projects_tree.heading("Título", text="Título")
        self.projects_tree.heading("Descripción", text="Descripción")
        self.projects_tree.heading("Empleados", text="Empleados")
        self.projects_tree.heading("Estado", text="Estado")
        self.projects_tree.heading("Fecha Vencimiento", text="Fecha Vencimiento")

        self.projects_tree.column("ID", width=40)
        self.projects_tree.column("Título", width=120)
        self.projects_tree.column("Descripción", width=150)
        self.projects_tree.column("Empleados", width=120)
        self.projects_tree.column("Estado", width=80)
        self.projects_tree.column("Fecha Vencimiento", width=100)

        self._load_projects()

    def _load_projects(self):
        """Cargar proyectos en la tabla."""
        self.projects_tree.delete(*self.projects_tree.get_children())
        self.projects_full_data = []

        projects = self.project_service.get_all_projects()

        for proj in projects:
            # Obtener el empleado asignado (relación 1:N, cada proyecto tiene 1 empleado)
            emp_id = proj.get('employee_id')
            emp_names = "Sin asignar"
            if emp_id:
                try:
                    emp = self.employee_service.get_employee_by_id(emp_id)
                    if emp:
                        emp_names = emp.get('username', 'Sin asignar')
                except Exception:
                    emp_names = "Sin asignar"
            
            project_data = (
                proj.get('project_id'),
                proj.get('title'),
                proj.get('description', ''),
                emp_names,
                proj.get('status', 'por hacer'),
                proj.get('due_date', 'N/A')
            )
            self.projects_full_data.append(project_data)
            self.projects_tree.insert('', 'end', values=project_data)

    def _filter_projects(self):
        """Filtrar proyectos en tiempo real."""
        search_term = self.projects_search.get().lower()
        self.projects_tree.delete(*self.projects_tree.get_children())
        
        for proj_data in self.projects_full_data:
            title = proj_data[1].lower() if proj_data[1] else ''
            description = proj_data[2].lower() if proj_data[2] else ''
            employee = proj_data[3].lower() if proj_data[3] else ''
            estado = proj_data[4].lower() if proj_data[4] else ''
            
            if search_term in title or search_term in description or search_term in employee or search_term in estado:
                self.projects_tree.insert('', 'end', values=proj_data)

    def _create_project_dialog(self):
        """Navegar al formulario de creación de proyecto."""
        # Navegar al CreateProjectFrame para permitir crear un nuevo proyecto
        try:
            self.controller.show_frame("CreateProjectFrame")
        except Exception as e:
            logger.exception("Error al abrir CreateProjectFrame")
            messagebox.showerror("Error", "No se pudo abrir el formulario. Revisa los datos e inténtalo de nuevo.")

    def _edit_project_dialog(self):
        """Diálogo para editar proyecto."""
        selected = self.projects_tree.focus()
        if not selected:
            messagebox.showerror("Error", "Seleccione un proyecto.")
            return

        proj_id = self.projects_tree.item(selected, 'values')[0]
        proj_data = self.project_service.get_project_by_id(proj_id)
        
        if not proj_data:
            messagebox.showerror("Error", "No se pudo cargar el proyecto.")
            return

        # Crear ventana emergente con scroll
        edit_window = tk.Toplevel(self)
        edit_window.title(f"Editar Proyecto - {proj_data['title']}")
        edit_window.geometry("550x550")
        edit_window.resizable(False, False)

        # Canvas con scroll
        canvas = tk.Canvas(edit_window, bg='white')
        scrollbar = ttk.Scrollbar(edit_window, orient="vertical", command=canvas.yview)
        scrollable_frame = tk.Frame(canvas, bg='white')
        
        scrollable_frame.bind(
            "<Configure>",
            lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
        )
        
        canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)
        
        canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        # Título
        tk.Label(scrollable_frame, text="Título:", font=('Arial', 10, 'bold'), bg='white').pack(anchor="w", padx=20, pady=(20, 5))
        title_var = tk.StringVar(value=proj_data.get('title', ''))
        title_entry = tk.Entry(scrollable_frame, textvariable=title_var, width=40, font=('Arial', 10))
        title_entry.pack(anchor="w", padx=20, fill="x", pady=(0, 15))

        # Descripción
        tk.Label(scrollable_frame, text="Descripción:", font=('Arial', 10, 'bold'), bg='white').pack(anchor="w", padx=20, pady=(10, 5))
        desc_text = tk.Text(scrollable_frame, width=40, height=5, font=('Arial', 10))
        desc_text.insert(tk.END, proj_data.get('description', ''))
        desc_text.pack(anchor="w", padx=20, fill="x", pady=(0, 15))

        # Estado
        tk.Label(scrollable_frame, text="Estado:", font=('Arial', 10, 'bold'), bg='white').pack(anchor="w", padx=20, pady=(10, 5))
        status_var = tk.StringVar(value=proj_data.get('status', 'Planning'))
        status_combo = ttk.Combobox(scrollable_frame, textvariable=status_var, 
                                   values=['Planning', 'In Progress', 'Completed', 'On Hold'], 
                                   state='readonly', width=37)
        status_combo.pack(anchor="w", padx=20, fill="x", pady=(0, 15))

        # Fecha Vencimiento
        tk.Label(scrollable_frame, text="Fecha Vencimiento (YYYY-MM-DD):", font=('Arial', 10, 'bold'), bg='white').pack(anchor="w", padx=20, pady=(10, 5))
        due_var = tk.StringVar(value=proj_data.get('due_date', ''))
        due_entry = tk.Entry(scrollable_frame, textvariable=due_var, width=40, font=('Arial', 10))
        due_entry.pack(anchor="w", padx=20, fill="x", pady=(0, 30))

        # Botones
        btn_frame = tk.Frame(scrollable_frame, bg='white')
        btn_frame.pack(fill="x", padx=20, pady=20)

        def save_changes():
            new_title = title_var.get().strip()
            new_desc = desc_text.get('1.0', tk.END).strip()
            new_status = status_var.get()
            new_due = due_var.get().strip()
            
            if not new_title:
                messagebox.showerror("Error", "El título no puede estar vacío.")
                return
            
            # Validar formato de fecha si se proporciona
            if new_due:
                try:
                    from datetime import datetime
                    parsed_date = datetime.strptime(new_due, "%Y-%m-%d")
                    # Permitir fecha actual o futura
                    if parsed_date.date() < datetime.now().date():
                        messagebox.showerror("Error", "La fecha de vencimiento no puede ser anterior a hoy.")
                        return
                except ValueError:
                    messagebox.showerror("Error", "Formato de fecha inválido. Use YYYY-MM-DD (ej: 2025-12-31).")
                    return
            
            # Confirmar antes de guardar cambios
            if not messagebox.askyesno("Confirmar", "¿Guardar los cambios del proyecto?"):
                return

            if self.project_service.update_project(proj_id, title=new_title, description=new_desc, 
                                                   status=new_status, due_date=new_due if new_due else None):
                messagebox.showinfo("Éxito", "Proyecto actualizado correctamente.")
                self._load_projects()
                edit_window.destroy()
            else:
                messagebox.showerror("Error", "No se pudo actualizar el proyecto.")

        ttk.Button(btn_frame, text="Guardar", command=save_changes).pack(side="left", padx=5)
        ttk.Button(btn_frame, text="Cancelar", command=edit_window.destroy).pack(side="left", padx=5)

    def _delete_project_dialog(self):
        """Diálogo para eliminar proyecto."""
        selected = self.projects_tree.focus()
        if not selected:
            messagebox.showerror("Error", "Seleccione un proyecto.")
            return

        proj_id = self.projects_tree.item(selected, 'values')[0]
        proj_title = self.projects_tree.item(selected, 'values')[1]

        if messagebox.askyesno("Confirmar", f"¿Eliminar proyecto '{proj_title}'?"):
            success = self.project_service.delete_project(proj_id)
            if success:
                messagebox.showinfo("Éxito", "Proyecto eliminado.")
                self._load_projects()
            else:
                messagebox.showerror("Error", "No se pudo eliminar el proyecto.")

    def _view_project_details(self):
        """Abrir ventana modal con detalles del proyecto seleccionado."""
        selected = self.projects_tree.focus()
        if not selected:
            messagebox.showerror("Error", "Seleccione un proyecto.")
            return

        proj_id = self.projects_tree.item(selected, 'values')[0]
        try:
            ProjectDetailsWindow(self, int(proj_id), self.project_service, self.employee_service)
        except Exception as e:
            logger.exception("Error al abrir detalles del proyecto")
            messagebox.showerror("Error", "No se pudo abrir el detalle. Inténtalo de nuevo.")
