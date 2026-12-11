import re
import tkinter as tk
from tkinter import messagebox, ttk


class RegisterPage(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent)
        self.controller = controller

        label = ttk.Label(self, text="✨ Únete a Nosotros", style="Header.TLabel")
        label.pack(pady=20)

        form_frame = ttk.Frame(self)
        form_frame.pack(pady=10, padx=40)

        ttk.Label(form_frame, text="Nombre:").grid(row=0, column=0, sticky="w", pady=3)
        self.nombre_entry = ttk.Entry(form_frame, width=30)
        self.nombre_entry.grid(row=0, column=1, pady=2)

        ttk.Label(form_frame, text="Apellido:").grid(row=1, column=0, sticky="w", pady=2)
        self.apellido_entry = ttk.Entry(form_frame, width=30)
        self.apellido_entry.grid(row=1, column=1, pady=2)

        ttk.Label(form_frame, text="Correo Electrónico:").grid(row=2, column=0, sticky="w", pady=2)
        self.correo_entry = ttk.Entry(form_frame, width=30)
        self.correo_entry.grid(row=2, column=1, pady=2)

        ttk.Label(form_frame, text="Contraseña:").grid(row=3, column=0, sticky="w", pady=2)
        self.password_entry = ttk.Entry(form_frame, show="*", width=30)
        self.password_entry.grid(row=3, column=1, pady=2)

        ttk.Label(form_frame, text="Confirmar Contraseña:").grid(row=4, column=0, sticky="w", pady=2)
        self.confirm_password_entry = ttk.Entry(form_frame, show="*", width=30)
        self.confirm_password_entry.grid(row=4, column=1, pady=2)

        register_button = ttk.Button(self, text="✅ Registrarse", command=self.register)
        register_button.pack(pady=20)

        login_button = ttk.Button(self, text="⬅ Volver al Login",
                                  command=lambda: controller.show_frame("login"))
        login_button.pack()

    def validate_email(self, email):
        return re.match(r"[^@]+@[^@]+\.[^@]+", email)

    def register(self):
        nombre = self.nombre_entry.get()
        apellido = self.apellido_entry.get()
        correo = self.correo_entry.get()
        password = self.password_entry.get()
        confirm_password = self.confirm_password_entry.get()

        if not all([nombre, apellido, correo, password, confirm_password]):
            messagebox.showerror("Error", "Todos los campos son obligatorios.")
            return
        
        if not self.validate_email(correo):
            messagebox.showerror("Error de Formato", "El formato del correo electrónico no es válido.")
            return

        if password != confirm_password:
            messagebox.showerror("Error de Contraseña", "Las contraseñas no coinciden.")
            return

        # Llamada corregida al servicio de negocio
        exito, mensaje = self.controller.usuario_service.registrar_usuario_nuevo(
            username=correo, 
            password_plana=password, 
            nombre=nombre, 
            apellido=apellido, 
            correo=correo
        )
        
        if exito:
            messagebox.showinfo("Éxito", mensaje)
            self.controller.show_frame("login")
        else:
            messagebox.showerror("Error de Registro", mensaje)

