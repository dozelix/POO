import tkinter as tk
from typing import Dict, Any, Optional

from config import UI_CONFIG
from frontend.login_frame import LoginFrame 
from frontend.employee_frame import EmployeeFrame 
from frontend.admin_frame import AdminFrame 


class AppController(tk.Tk):
    """
    Controlador principal de la aplicación (Hereda de tk.Tk).
    """

    # 🚨 CORRECCIÓN CRÍTICA: Acepta 'services' y *args, **kwargs. 
    # Solo pasa *args, **kwargs a la clase padre (tk.Tk).
    def __init__(self, services: Dict[str, Any], *args, **kwargs):
        
        # Llama al constructor de tk.Tk (la clase padre)
        super().__init__(*args, **kwargs)
        
        # 1. Inyección de Dependencias de Servicios (Manejado internamente)
        self.services = services
        self.auth_service = services.get('auth')

        # 2. Estado de la Sesión
        self.current_user_id: Optional[int] = None
        self.current_username: Optional[str] = None
        self.current_user_rol: Optional[str] = None

        # 3. Configuración de la Ventana Principal
        self.title(UI_CONFIG.get('window_title', 'Sistema de Gestión'))
        self.geometry(UI_CONFIG.get('window_size', '800x600'))
        self.configure(padx=20, pady=20)

        # 4. Contenedor de Frames
        container = tk.Frame(self)
        container.pack(side="top", fill="both", expand=True)
        container.grid_rowconfigure(0, weight=1)
        container.grid_columnconfigure(0, weight=1)

        self.frames: Dict[str, tk.Frame] = {}
        self._initialize_frames(container)
        
        self.show_frame("LoginFrame")

    def _initialize_frames(self, container):
        """Inicializa todos los Frames y les inyecta los servicios."""

        frame_classes = {
            "LoginFrame": LoginFrame,
            "EmployeeFrame": EmployeeFrame,
            "AdminFrame": AdminFrame, 
        }

        for name, FrameClass in frame_classes.items():
            # Inyecta el controlador (self) y el diccionario de servicios a todos los Frames
            frame = FrameClass(parent=container, controller=self, services=self.services)
            self.frames[name] = frame
            frame.grid(row=0, column=0, sticky="nsew")

    def show_frame(self, page_name: str):
        """Muestra el Frame solicitado."""
        if page_name in self.frames:
            if hasattr(self.frames[page_name], 'on_show'):
                 self.frames[page_name].on_show() 
            self.frames[page_name].tkraise()
        else:
            print(f"Error: Frame '{page_name}' no encontrado.")
            
    def logout(self):
        """Cierra la sesión y redirige al Login."""
        self.current_user_id = None
        self.current_username = None
        self.current_user_rol = None
        # Intentar limpiar campos del LoginFrame si existe
        lf = self.frames.get('LoginFrame')
        if lf and hasattr(lf, 'clear_credentials'):
            try:
                lf.clear_credentials()
            except Exception:
                pass

        self.show_frame("LoginFrame")
        
    def run(self):
        """Inicia el bucle principal de la aplicación Tkinter."""
        self.mainloop()