"""
Punto de entrada principal de la aplicación.
Inicializa la base de datos, crea los servicios y lanza la interfaz gráfica.
"""
import tkinter as tk
from tkinter import messagebox
from typing import Dict, Any, Optional
import logging.config
import sys

# Importar configuración
from config import UI_CONFIG, LOGGING_CONFIG, API_CONFIG

# Configurar Logging
logging.config.dictConfig(LOGGING_CONFIG)
logger = logging.getLogger(__name__)

# Importar inicialización de BD
from __init__database import init_database

# Importar CRUD
from database import EmployeeCRUD, ProjectCRUD, DepartmentCRUD, IndicatorCRUD

# Importar Servicios
from backend.services.auth_service import AuthService
from backend.services.employee_service import EmployeeService
from backend.services.project_service import ProjectService
from backend.services.department_service import DepartmentService
from backend.services.indicator_service import IndicatorService

# Importar Parser e Indicadores
from backend.parsers.indicator_parser import MindicadorParser

# Importar Frames
from frontend.login_frame import LoginFrame 
from frontend.employee_frame import EmployeeFrame 
from frontend.admin_frame import AdminFrame 
from frontend.create_employee_frame import CreateEmployeeFrame 
from frontend.create_project_frame import CreateProjectFrame


def initialize_services() -> Dict[str, Any]:
    """
    Crea e inyecta todos los servicios de la aplicación.
    Retorna un diccionario de servicios para inyectarlos en los Frames.
    """
    logger.info("Inicializando servicios...")
    
    # 1. Crear instancias de CRUD
    employee_crud = EmployeeCRUD()
    project_crud = ProjectCRUD()
    department_crud = DepartmentCRUD()
    indicator_crud = IndicatorCRUD()
    
    # 2. Crear Servicios con sus dependencias
    auth_service = AuthService(employee_crud=employee_crud)
    employee_service = EmployeeService(
        employee_crud=employee_crud,
        project_crud=project_crud,
        department_crud=department_crud
    )
    project_service = ProjectService(
        project_crud=project_crud,
        employee_crud=employee_crud
    )
    department_service = DepartmentService(
        department_crud=department_crud,
        employee_crud=employee_crud
    )
    
    # 3. Crear Parser e Indicador Service
    parser = MindicadorParser()
    indicator_service = IndicatorService(
        api_config=API_CONFIG.get('mindicador', {}),
        parser=parser,
        indicator_crud=indicator_crud
    )
    
    # 4. Retornar diccionario de servicios
    services = {
        'auth': auth_service,
        'employee': employee_service,
        'project': project_service,
        'department': department_service,
        'indicator': indicator_service,
    }
    
    logger.info("✓ Servicios inicializados correctamente.")
    return services


class AppController(tk.Tk):
    """
    Controlador principal de la aplicación (Hereda de tk.Tk).
    Gestiona el estado, la navegación entre Frames (vistas) 
    y la inyección de servicios a las capas de presentación.
    """

    def __init__(self, services: Dict[str, Any]):
        super().__init__()
        
        # 1. Inyección de Dependencias de Servicios (el diccionario completo)
        self.services = services
        self.auth_service = services.get('auth')

        # 2. Estado de la Sesión
        self.current_user_id: Optional[int] = None
        self.current_username: Optional[str] = None
        self.current_user_rol: Optional[str] = None

        # 3. Configuración de la Ventana Principal
        self.title(UI_CONFIG.get('window_title', 'Sistema de Gestión'))
        self.geometry(UI_CONFIG.get('window_size', '900x700'))
        self.configure(padx=10, pady=10)
        self.resizable(False, False)

        # 4. Contenedor de Frames
        container = tk.Frame(self)
        container.pack(side="top", fill="both", expand=True)

        # 5. Inicialización de Frames
        self.frames: Dict[str, tk.Frame] = {}
        self._initialize_frames(container)
        
        # Mostrar la pantalla inicial (LoginFrame)
        self.show_frame("LoginFrame")
        logger.info("✓ Interfaz gráfica inicializada. Mostrando LoginFrame.")

    def _initialize_frames(self, container):
        """Inicializa todos los Frames y los almacena."""

        frame_classes = {
            "LoginFrame": LoginFrame,
            "EmployeeFrame": EmployeeFrame,
            "AdminFrame": AdminFrame,
            "CreateEmployeeFrame": CreateEmployeeFrame,
            "CreateProjectFrame": CreateProjectFrame,
        }

        for name, FrameClass in frame_classes.items():
            # Inyecta el controlador (self) y el diccionario de servicios
            frame = FrameClass(parent=container, controller=self, services=self.services)
            self.frames[name] = frame
            # Usar place() para que todos ocupen el mismo espacio, evitando conflictos de geometry managers
            frame.place(x=0, y=0, relwidth=1, relheight=1)

    def show_frame(self, page_name: str):
        """Muestra el Frame solicitado y lo trae al frente."""
        if page_name in self.frames:
            # tkraise() en cada Frame es crucial para que se carguen los datos
            # y se actualice la interfaz antes de ser visible.
            self.frames[page_name].tkraise()
            logger.info(f"Navegando a: {page_name}")
        else:
            logger.error(f"Frame '{page_name}' no encontrado.")
            
    def logout(self):
        """Cierra la sesión y redirige al Login."""
        self.current_user_id = None
        self.current_username = None
        self.current_user_rol = None
        logger.info("Sesión cerrada.")
        self.show_frame("LoginFrame")
        
    def run(self):
        """Inicia el bucle principal de la aplicación Tkinter."""
        self.mainloop()


def main():
    """
    Función principal de la aplicación.
    Ejecuta el flujo completo de inicialización.
    """
    try:
        logger.info("=" * 60)
        logger.info("INICIANDO APLICACIÓN DE GESTIÓN")
        logger.info("=" * 60)
        
        # 1. Inicializar la base de datos (no abortar si falla; la app puede seguir en modo degradado)
        logger.info("Paso 1: Inicializando base de datos...")
        bd_ok = init_database()
        if not bd_ok:
            logger.warning("! La inicialización de la base de datos falló. Continuando en modo degradado. Algunas funcionalidades que requieren BD pueden no estar disponibles.")
        
        # 2. Crear e inyectar servicios
        logger.info("Paso 2: Creando servicios...")
        services = initialize_services()
        
        # 3. Crear y ejecutar la aplicación GUI
        logger.info("Paso 3: Lanzando interfaz gráfica...")
        app = AppController(services)
        if not bd_ok:
            messagebox.showwarning(
                "Base de datos no disponible",
                "No se pudo inicializar la base de datos (revisa tu .env y que MySQL esté corriendo). "
                "La aplicación funcionará en modo degradado: los listados aparecerán vacíos.",
            )
        app.run()
        
        logger.info("=" * 60)
        logger.info("APLICACIÓN FINALIZADA")
        logger.info("=" * 60)
        
    except Exception as e:
        logger.exception(f"Error fatal en la aplicación: {e}")
        return False
    
    return True


if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)