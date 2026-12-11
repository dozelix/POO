import tkinter as tk
from tkinter import ttk

from persistencia.destinos_repo import DestinosRepository
from persistencia.reservas_repo import ReservasRepository
from persistencia.usuarios_repo import UsuarioRepository
from servicio_negocio.destinos_service import DestinosService
from servicio_negocio.pais_service import PaisService
from servicio_negocio.paquetes_service import PaquetesService
from servicio_negocio.reserva_service import ReservaService
from servicio_negocio.usuario_service import UsuarioService
from ui.admin_dashboard import AdminDashboard
from ui.client_dashboard import ClientDashboard
from ui.login_page import LoginPage
from ui.register_page import RegisterPage
from ui.theme import PRIMARY_COLOR, SECONDARY_COLOR, TEXT_COLOR, BUTTON_HOVER_COLOR, TREEVIEW_HEADER_BG, WHITE, BORDER_COLOR, MAIN_FONT, HEADER_FONT, BUTTON_FONT

PAGES = (("login", LoginPage), ("register", RegisterPage), ("client", ClientDashboard), ("admin", AdminDashboard))


class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Agencia de Viajes")
        self.geometry("1200x750")

        # Servicios de la app (inyectados a las paginas via controller)
        self.usuario_service = UsuarioService(repo=UsuarioRepository())
        self.destinos_service = DestinosService(repo=DestinosRepository())
        self.paquetes_service = PaquetesService()
        self.reserva_service = ReservaService(reservas_repository=ReservasRepository())
        self.pais_service = PaisService()

        style = ttk.Style(self)
        style.theme_use('clam')


        self.configure(background=SECONDARY_COLOR)

        style.configure("TFrame", background=SECONDARY_COLOR)
        style.configure("TLabel", background=SECONDARY_COLOR, foreground=TEXT_COLOR, font=MAIN_FONT)
        style.configure("Header.TLabel", font=HEADER_FONT, foreground=PRIMARY_COLOR)
        style.configure("TButton", background=PRIMARY_COLOR, foreground=WHITE, font=BUTTON_FONT, borderwidth=0, padding=8)
        style.map("TButton",
                  background=[('active', BUTTON_HOVER_COLOR)],
                  relief=[('pressed', 'sunken')])
        
        style.configure("Menu.TButton", font=("Segoe UI", 11), padding=(15, 10), relief="flat", background=SECONDARY_COLOR, foreground=TEXT_COLOR, anchor="w")
        style.map("Menu.TButton",
                  background=[('active', PRIMARY_COLOR), ('selected', PRIMARY_COLOR)], foreground=[('active', WHITE), ('selected', WHITE)])
        
        style.configure("TEntry", padding=5, fieldbackground=WHITE)
        style.configure("TLabelframe", background=SECONDARY_COLOR, bordercolor=BORDER_COLOR, relief="solid", borderwidth=1)
        style.configure("TLabelframe.Label", background=SECONDARY_COLOR, foreground=PRIMARY_COLOR, font=("Segoe UI", 11, "bold"))

        style.configure("Treeview.Heading", background=TREEVIEW_HEADER_BG, foreground=TEXT_COLOR, font=("Segoe UI", 10, "bold"), padding=8)
        style.configure("Treeview", rowheight=25, fieldbackground=WHITE, background=WHITE)
        style.map("Treeview.Heading", background=[('active', PRIMARY_COLOR)], foreground=[('active', WHITE)])

        self.current_user = None

        container = ttk.Frame(self, style="TFrame")
        container.pack(side="top", fill="both", expand=True)
        container.grid_rowconfigure(0, weight=1)
        container.grid_columnconfigure(0, weight=1)

        self.frames = {}
        for name, Page in PAGES:
            frame = Page(container, self)
            self.frames[name] = frame
            frame.grid(row=0, column=0, sticky="nsew")

        self.show_frame("login")

    def show_frame(self, name):
        frame = self.frames[name]
        if hasattr(frame, 'on_show'):
            frame.on_show()
        frame.tkraise()

