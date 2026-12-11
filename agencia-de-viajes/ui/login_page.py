import tkinter as tk
from tkinter import messagebox, ttk

from database import crear_conexion


class LoginPage(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent)
        self.controller = controller

        label = ttk.Label(self, text="👋 ¡Hola! Inicia Sesión", style="Header.TLabel")
        label.pack(pady=20)

        ttk.Label(self, text="Correo Electrónico:").pack(pady=(10, 2))
        self.username_entry = ttk.Entry(self)
        self.username_entry.pack(pady=5)

        ttk.Label(self, text="Contraseña:").pack(pady=5)
        self.password_entry = ttk.Entry(self, show="*")
        self.password_entry.pack(pady=5)

        login_button = ttk.Button(self, text="🔐 Entrar", command=self.login)
        login_button.pack(pady=20)

        register_button = ttk.Button(self, text="📝 Crear Cuenta Nueva",
                                     command=lambda: controller.show_frame("register"))
        register_button.pack()

    def login(self):
        correo = self.username_entry.get()
        password = self.password_entry.get()
        
        usuario, mensaje = self.controller.usuario_service.autenticar_usuario(correo, password)
        
        if usuario:
            self.controller.current_user = usuario
            
            # Verificar rol (Consulta directa para asegurar)
            conn = crear_conexion()
            if conn is None:
                messagebox.showerror("Error", "Sin conexión a la base de datos. Inténtalo de nuevo.")
                return
            cursor = conn.cursor()
            try:
                cursor.execute("SELECT rol FROM usuarios WHERE id = %s", (usuario.id,))
                res = cursor.fetchone()
                rol = res[0] if res else 'cliente'
            finally:
                cursor.close()
                conn.close()

            if rol == 'admin':
                self.controller.show_frame("admin")
            else:
                self.controller.show_frame("client")
        else:
            messagebox.showerror("Error", mensaje)

