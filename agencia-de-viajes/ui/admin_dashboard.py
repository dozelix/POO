import tkinter as tk
from tkinter import messagebox, ttk



class AdminDashboard(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent)
        self.controller = controller
        
        # Header
        header_frame = ttk.Frame(self)
        header_frame.pack(fill="x", padx=20, pady=10)
        ttk.Label(header_frame, text="🛠 Panel de Administrador", style="Header.TLabel").pack(side="left")
        ttk.Button(header_frame, text="🚪 Salir", command=self.logout).pack(side="right")

        # Content
        content_frame = ttk.LabelFrame(self, text="Gestión de Reservas Globales")
        content_frame.pack(fill="both", expand=True, padx=20, pady=10)

        # Toolbar
        toolbar = ttk.Frame(content_frame)
        toolbar.pack(fill="x", padx=5, pady=5)
        
        ttk.Button(toolbar, text="🔄 Actualizar Lista", command=self.cargar_reservas).pack(side="left", padx=5)
        ttk.Button(toolbar, text="✏ Editar Seleccionada", command=self.editar_reserva).pack(side="left", padx=5)
        ttk.Button(toolbar, text="❌ Eliminar Seleccionada", command=self.eliminar_reserva).pack(side="left", padx=5)

        # Buscador por correo
        ttk.Label(toolbar, text="|").pack(side="left", padx=10)
        self.search_entry = ttk.Entry(toolbar, width=25)
        self.search_entry.pack(side="left", padx=5)
        ttk.Button(toolbar, text="🔍 Buscar por Correo", command=self.buscar_reservas).pack(side="left", padx=5)
        
        # Treeview
        cols = ('ID', 'Usuario', 'Item', 'Tipo', 'Fecha', 'Pax', 'Creada')
        self.tree = ttk.Treeview(content_frame, columns=cols, show='headings')
        for col in cols:
            self.tree.heading(col, text=col)
            self.tree.column(col, width=100)
        self.tree.column('Usuario', width=150)
        self.tree.column('Item', width=200)
        self.tree.pack(fill="both", expand=True, padx=5, pady=5)

    def on_show(self):
        self.cargar_reservas()

    def logout(self):
        self.controller.current_user = None
        self.controller.show_frame("login")

    def buscar_reservas(self):
        termino = self.search_entry.get()
        self.cargar_reservas(filtro_correo=termino)

    def cargar_reservas(self, filtro_correo=None):
        for i in self.tree.get_children():
            self.tree.delete(i)

        # Sin SQL en la UI: el servicio/repositorio resuelven la consulta.
        for row in self.controller.reserva_service.listar_reservas_globales(filtro_correo):
            self.tree.insert('', 'end', values=row)

    def eliminar_reserva(self):
        selected = self.tree.focus()
        if not selected:
            messagebox.showwarning("Atención", "Selecciona una reserva para eliminar.")
            return

        reserva_id = self.tree.item(selected, 'values')[0]
        confirm = messagebox.askyesno("Confirmar", f"¿Estás seguro de eliminar la reserva ID {reserva_id}?\nEsta acción es irreversible.")

        if confirm:
            if self.controller.reserva_service.eliminar_reserva(reserva_id):
                messagebox.showinfo("Éxito", "Reserva eliminada.")
                self.cargar_reservas()
            else:
                messagebox.showerror("Error", "No se pudo eliminar la reserva. Revisa la consola para más detalle.")

    def editar_reserva(self):
        selected = self.tree.focus()
        if not selected:
            messagebox.showwarning("Atención", "Selecciona una reserva para editar.")
            return
            
        values = self.tree.item(selected, 'values')
        reserva_id = values[0]
        current_pax = values[5]
        
        # Ventana emergente simple
        edit_win = tk.Toplevel(self)
        edit_win.title(f"Editar Reserva {reserva_id}")
        edit_win.geometry("300x150")
        
        ttk.Label(edit_win, text="Nueva Cantidad de Personas:").pack(pady=10)
        pax_entry = ttk.Entry(edit_win)
        pax_entry.insert(0, current_pax)
        pax_entry.pack(pady=5)
        
        def guardar_cambios():
            exito, mensaje = self.controller.reserva_service.actualizar_cantidad_reserva(
                reserva_id, pax_entry.get()
            )
            if not exito:
                messagebox.showerror("Error", mensaje)
                return
            messagebox.showinfo("Éxito", mensaje)
            edit_win.destroy()
            self.cargar_reservas()

        ttk.Button(edit_win, text="Guardar", command=guardar_cambios).pack(pady=10)
