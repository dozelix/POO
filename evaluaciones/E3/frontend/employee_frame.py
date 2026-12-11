import tkinter as tk
from tkinter import ttk, messagebox, simpledialog
from frontend.project_details_window import ProjectDetailsWindow
from typing import Dict, Any
import logging

logger = logging.getLogger(__name__)


class EmployeeFrame(tk.Frame):
    """
    Panel principal para empleados.
    Contiene 2 pestañas: Proyectos e Indicadores.
    """

    def __init__(self, parent, controller, services: Dict[str, Any]):
        super().__init__(parent)
        self.controller = controller
        
    # Inyección de servicios
        self.project_service = services.get('project')
        self.indicator_service = services.get('indicator')
        self.employee_service = services.get('employee')
        
        if not all([self.project_service, self.indicator_service]):
            messagebox.showerror("Error", "Servicios no inyectados correctamente.")
    
        
        self._create_ui()

    def _create_ui(self):
        """Crea la interfaz con pestañas (Notebook)."""
        # Header
        header_frame = tk.Frame(self, bg='#2c3e50')
        header_frame.pack(fill="x", pady=5)
        
        self.user_label = tk.Label(
            header_frame,
            text="",
            font=('Arial', 14, 'bold'),
            bg='#2c3e50',
            fg='white',
            pady=10
        )
        self.user_label.pack()

        # Notebook (Tabs)
        notebook = ttk.Notebook(self)
        notebook.pack(fill="both", expand=True, padx=10, pady=10)

        # Crear pestañas
        self.projects_tab = tk.Frame(notebook)
        self.indicators_tab = tk.Frame(notebook)

        notebook.add(self.projects_tab, text="Proyectos Asignados")
        notebook.add(self.indicators_tab, text="Indicadores Económicos")

        # Inicializar cada pestaña
        self._setup_projects_tab()
        self._setup_indicators_tab()

        # Footer
        footer_frame = tk.Frame(self)
        footer_frame.pack(fill="x", pady=10)
    # Botón para volver cuando un admin esté 'suplantando' a un empleado
        self._return_btn = ttk.Button(footer_frame, text="Volver al Admin", command=self._return_to_admin)
    # No lo mostramos por defecto; se mostrará en tkraise() si procede.

        ttk.Button(footer_frame, text="Cerrar Sesión", command=self.controller.logout).pack(side="right", padx=10)

    # ============================================
    # PESTAÑA 1: PROYECTOS ASIGNADOS
    # ============================================

    def _setup_projects_tab(self):
        """Configurar la vista de proyectos asignados."""
        # Botones de acción
        btn_frame = tk.Frame(self.projects_tab)
        btn_frame.pack(fill="x", padx=10, pady=10)

        ttk.Button(btn_frame, text="Refrescar", command=self._load_projects).pack(side="left", padx=5)
        ttk.Button(btn_frame, text="Marcar Completado", command=self._mark_project_completed).pack(side="left", padx=5)
        ttk.Button(btn_frame, text="Ver detalles", command=self._view_project_details).pack(side="left", padx=5)

        # Tabla de proyectos
        tree_frame = tk.Frame(self.projects_tab)
        tree_frame.pack(fill="both", expand=True, padx=10, pady=10)

        scrollbar = ttk.Scrollbar(tree_frame)
        scrollbar.pack(side="right", fill="y")

        self.projects_tree = ttk.Treeview(
            tree_frame,
            columns=("ID", "Título", "Descripción", "Estado", "Completado"),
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
        self.projects_tree.heading("Estado", text="Estado")
        self.projects_tree.heading("Completado", text="Completado")

        self.projects_tree.column("ID", width=40)
        self.projects_tree.column("Título", width=150)
        self.projects_tree.column("Descripción", width=250)
        self.projects_tree.column("Estado", width=100)
        self.projects_tree.column("Completado", width=80)

    def _load_projects(self):
        """Cargar proyectos asignados al empleado actual."""
        self.projects_tree.delete(*self.projects_tree.get_children())
        
        emp_id = self.controller.current_user_id
        if not emp_id:
            return

        try:
            projects = self.project_service.get_project_by_employee(emp_id)
            
            if not projects:
                self.projects_tree.insert('', 'end', values=(
                    "N/A", "No hay proyectos asignados", "", "", ""
                ))
                return

            for proj in projects:
                self.projects_tree.insert('', 'end', values=(
                    proj.get('project_id'),
                    proj.get('title'),
                    proj.get('description', ''),
                    proj.get('estado', 'PENDING'),
                    "✓" if proj.get('completed') else "✗"
                ))
        except Exception as e:
            messagebox.showerror("Error", f"No se pudo cargar proyectos: {str(e)}")

    def _mark_project_completed(self):
        """Marcar proyecto como completado."""
        selected = self.projects_tree.focus()
        if not selected:
            messagebox.showerror("Error", "Seleccione un proyecto.")
            return

        proj_id = self.projects_tree.item(selected, 'values')[0]
        
        try:
            success = self.project_service.update_project(proj_id, completed=True)
            if success:
                messagebox.showinfo("Éxito", "Proyecto marcado como completado.")
                self._load_projects()
            else:
                messagebox.showerror("Error", "No se pudo actualizar el proyecto.")
        except Exception as e:
            messagebox.showerror("Error", f"Error: {str(e)}")

    def _view_project_details(self):
        """Abrir ventana modal con detalles del proyecto seleccionado (empleado)."""
        selected = self.projects_tree.focus()
        if not selected:
            messagebox.showerror("Error", "Seleccione un proyecto.")
            return

        proj_id = self.projects_tree.item(selected, 'values')[0]
        try:
            emp_service = getattr(self, 'employee_service', None) or self.controller.services.get('employee')
            ProjectDetailsWindow(self, int(proj_id), self.project_service, emp_service)
        except Exception as e:
            logger.exception("Error al abrir detalles del proyecto")
            messagebox.showerror("Error", f"No se pudo abrir detalles: {e}")

    # ============================================
    # PESTAÑA 2: INDICADORES ECONÓMICOS
    # ============================================

    def _setup_indicators_tab(self):
        """Configurar la vista de indicadores económicos."""
        # Controles de consulta
        control_frame = tk.Frame(self.indicators_tab)
        control_frame.pack(fill="x", padx=10, pady=10)

        tk.Label(control_frame, text="Seleccione indicador:", font=('Arial', 10)).pack(side="left", padx=5)
        
        self.indicator_var = tk.StringVar(value="dolar")
        indicators = ["uf", "dolar", "euro", "ipc", "utm"]
        indicator_menu = ttk.Combobox(control_frame, textvariable=self.indicator_var, values=indicators, state="readonly", width=15)
        indicator_menu.pack(side="left", padx=5)

        ttk.Button(control_frame, text="Consultar", command=self._query_indicator).pack(side="left", padx=5)
        # Se cambia el botón de 'Guardar' a 'Refrescar' ya que las consultas se registran automáticamente.
        ttk.Button(control_frame, text="Refrescar", command=self._load_saved_indicators).pack(side="left", padx=5)

        # Tabla de indicadores guardados
        tree_frame = tk.Frame(self.indicators_tab)
        tree_frame.pack(fill="both", expand=True, padx=10, pady=10)

        scrollbar = ttk.Scrollbar(tree_frame)
        scrollbar.pack(side="right", fill="y")

        self.indicators_tree = ttk.Treeview(
            tree_frame,
            columns=("ID", "Indicador", "Valor", "Fecha", "Sitio"),
            show="headings",
            yscrollcommand=scrollbar.set,
            height=15
        )
        self.indicators_tree.pack(fill="both", expand=True)
        scrollbar.config(command=self.indicators_tree.yview)

        # Configurar columnas
        self.indicators_tree.heading("ID", text="ID")
        self.indicators_tree.heading("Indicador", text="Indicador")
        self.indicators_tree.heading("Valor", text="Valor")
        self.indicators_tree.heading("Fecha", text="Fecha")
        self.indicators_tree.heading("Sitio", text="Sitio Proveedor")

        self.indicators_tree.column("ID", width=40)
        self.indicators_tree.column("Indicador", width=100)
        self.indicators_tree.column("Valor", width=100)
        self.indicators_tree.column("Fecha", width=150)
        self.indicators_tree.column("Sitio", width=150)

        # Variable para almacenar datos consultados
        self.current_indicator_data = None
        
        self._load_saved_indicators()

    def _query_indicator(self):
        """Consultar indicador desde la API con barra de carga y feedback."""
        indicator_name = self.indicator_var.get()
        
        # Crear ventana de progreso
        progress_window = tk.Toplevel(self)
        progress_window.title("Consultando Indicador")
        progress_window.geometry("400x150")
        progress_window.resizable(False, False)
        progress_window.grab_set()
        
        # Centrar ventana
        progress_window.transient(self.winfo_toplevel())
        progress_window.geometry("+%d+%d" % (
            self.winfo_toplevel().winfo_x() + 200,
            self.winfo_toplevel().winfo_y() + 200
        ))
        
        # Etiqueta de estado
        status_label = tk.Label(
            progress_window,
            text=f"Consultando {indicator_name}...",
            font=('Arial', 12),
            pady=20
        )
        status_label.pack()
        
        # Barra de progreso
        progress_bar = ttk.Progressbar(
            progress_window,
            mode='indeterminate',
            length=300
        )
        progress_bar.pack(pady=10, padx=20)
        progress_bar.start()
        
        # Actualizar interfaz
        progress_window.update()
        
        try:
            # Consultar indicador
            indicator_data = self.indicator_service.consult_and_save(
                indicator_type=indicator_name,
                date_or_period="",
                user_id=self.controller.current_user_id
            )
            
            if indicator_data:
                # Éxito
                status_label.config(text="Consulta exitosa", fg="green")
                progress_bar.stop()
                progress_window.after(2000, progress_window.destroy)
                
                self.current_indicator_data = {
                    'nombre_indicador': indicator_data.nombre_indicador,
                    'monto_valor': indicator_data.monto_valor,
                    'fecha_valor': indicator_data.fecha_valor
                }
                
                # Mostrar resultado
                messagebox.showinfo(
                    "Éxito",
                    f"Indicador: {indicator_data.nombre_indicador}\n"
                    f"Valor: {indicator_data.monto_valor}\n"
                    f"Fecha: {indicator_data.fecha_valor}"
                )
                
                # Refrescar tabla
                self._load_saved_indicators()
            else:
                status_label.config(text="Error: Respuesta vacía", fg="red")
                progress_bar.stop()
                progress_window.after(2000, progress_window.destroy)
                messagebox.showerror("Error", "No se obtuvo respuesta de la API")
                
        except Exception as e:
            # Error
            error_msg = f"Error en consulta: {str(e)}"
            status_label.config(text=error_msg, fg="red")
            progress_bar.stop()
            progress_window.after(3000, progress_window.destroy)
            
            messagebox.showerror(
                "Error en Consulta",
                f"No se pudo consultar el indicador.\n\n"
                f"Detalles: {str(e)}\n\n"
                f"Verifique su conexión a Internet e intente de nuevo."
            )

    def _save_indicator(self):
        """Guardar indicador consultado en la BD."""
        if not self.current_indicator_data:
            messagebox.showerror("Error", "Primero debe consultar un indicador.")
            return

        try:
            # TODO: Implementar guardado en BD
            messagebox.showinfo("Éxito", "Indicador guardado exitosamente.")
            self._load_saved_indicators()
        except Exception as e:
            messagebox.showerror("Error", f"No se pudo guardar: {str(e)}")

    def _load_saved_indicators(self):
        """Cargar indicadores guardados del empleado actual desde la base de datos y mostrarlos en la tabla."""
        self.indicators_tree.delete(*self.indicators_tree.get_children())
        emp_id = self.controller.current_user_id
        if not emp_id:
            return
        try:
            # Obtener todos los indicadores guardados
            indicadores = self.indicator_service.get_history()
            # Filtrar solo los del usuario actual
            indicadores_usuario = [ind for ind in indicadores if ind.get('usuario_id') == emp_id]
            if not indicadores_usuario:
                self.indicators_tree.insert('', 'end', values=(
                    "N/A", "No hay indicadores registrados", "", "", ""
                ))
                return
            for ind in indicadores_usuario:
                self.indicators_tree.insert('', 'end', values=(
                    ind.get('indicator_id', ''),
                    ind.get('nombre_indicador', ''),
                    ind.get('monto_valor', ''),
                    ind.get('fecha_valor', ''),
                    ind.get('sitio_proveedor', '')
                ))
        except Exception as e:
            messagebox.showerror("Error", f"No se pudo cargar indicadores: {str(e)}")

    def tkraise(self):
        """Actualizar datos al mostrar el frame."""
        # Actualizar etiqueta de usuario
        user_info = f"Usuario: {self.controller.current_username} ({self.controller.current_user_rol})"
        self.user_label.config(text=user_info)
        
        # Cargar datos
        self._load_projects()
        self._load_saved_indicators()
        
        # Mostrar u ocultar botón de retorno según si hay impersonación de admin
        if getattr(self.controller, '_admin_impersonation', None):
            # Empaquetar el botón si no está visible
            try:
                if not self._return_btn.winfo_ismapped():
                    self._return_btn.pack(side="right", padx=10)
            except Exception:
                pass
        else:
            try:
                # Ocultar si no corresponde
                if self._return_btn.winfo_ismapped():
                    self._return_btn.pack_forget()
            except Exception:
                pass
        
        super().tkraise()

    def _return_to_admin(self):
        """Restaura la sesión del admin y vuelve al AdminFrame."""
        backup = getattr(self.controller, '_admin_impersonation', None)
        if not backup:
            # No hay nada que restaurar; volver al panel principal
            self.controller.show_frame("AdminFrame")
            return

        # Restaurar datos de sesión del admin
        self.controller.current_user_id = backup.get('user_id')
        self.controller.current_username = backup.get('username')
        self.controller.current_user_rol = backup.get('rol')

        # Eliminar la marca de impersonación
        try:
            delattr(self.controller, '_admin_impersonation')
        except Exception:
            try:
                del self.controller._admin_impersonation
            except Exception:
                pass

        # Volver al AdminFrame
        self.controller.show_frame("AdminFrame")