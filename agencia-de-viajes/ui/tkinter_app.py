"""Compatibilidad: la ventana principal vive en ui/app_window.py.

Se mantiene este modulo para no romper imports existentes (`from ui.tkinter_app import App`).
Las paginas estan en ui/login_page.py, ui/register_page.py,
ui/client_dashboard.py y ui/admin_dashboard.py; el tema en ui/theme.py.
"""

from ui.app_window import App

__all__ = ["App"]
