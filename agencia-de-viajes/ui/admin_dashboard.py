import tkinter as tk
from tkinter import messagebox, ttk

from database import crear_conexion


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
            
        conn = crear_conexion()
        if not conn: return
        cursor = conn.cursor()
        try:
            query = """
                SELECT r.id, u.correo, 
                       COALESCE(d.nombre, p.nombre) as item,
                       CASE WHEN r.destino_id IS NOT NULL THEN 'Destino' ELSE 'Paquete' END as tipo,
                       r.fecha_reserva, r.cantidad_personas, r.fecha_creacion
                FROM reservas r
                JOIN usuarios u ON r.usuario_id = u.id
                LEFT JOIN destinos d ON r.destino_id = d.id
                LEFT JOIN paquetes p ON r.paquete_id = p.id
            """
            
            if filtro_correo:
                query += " WHERE u.correo LIKE %s"
                params = (f"%{filtro_correo}%",)
            else:
                params = ()
            
            query += " ORDER BY r.id DESC"
            
            cursor.execute(query, params)
            for row in cursor.fetchall():
                self.tree.insert('', 'end', values=row)
        except Exception as e:
            messagebox.showerror("Error", f"No se pudieron cargar las reservas: {e}")
        finally:
            cursor.close()
            conn.close()

    def eliminar_reserva(self):
        selected = self.tree.focus()
        if not selected:
            messagebox.showwarning("Atención", "Selecciona una reserva para eliminar.")
            return
        
        reserva_id = self.tree.item(selected, 'values')[0]
        confirm = messagebox.askyesno("Confirmar", f"¿Estás seguro de eliminar la reserva ID {reserva_id}?\nEsta acción es irreversible.")
        
        if confirm:
            conn = crear_conexion()
            if conn is None:
                messagebox.showerror("Error", "Sin conexión a la base de datos.")
                return
            cursor = conn.cursor()
            try:
                cursor.execute("DELETE FROM reservas WHERE id = %s", (reserva_id,))
                conn.commit()
                messagebox.showinfo("Éxito", "Reserva eliminada.")
                self.cargar_reservas()
            except Exception as e:
                messagebox.showerror("Error", f"Error al eliminar: {e}")
            finally:
                cursor.close()
                conn.close()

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
            nuevo_pax = pax_entry.get()
            if not nuevo_pax.isdigit() or int(nuevo_pax) < 1:
                messagebox.showerror("Error", "Ingresa un número válido.")
                return
                
            conn = crear_conexion()
            if conn is None:
                messagebox.showerror("Error", "Sin conexión a la base de datos.")
                return
            cursor = conn.cursor()
            try:
                cursor.execute("UPDATE reservas SET cantidad_personas = %s WHERE id = %s", (nuevo_pax, reserva_id))
                conn.commit()
                messagebox.showinfo("Éxito", "Reserva actualizada.")
                edit_win.destroy()
                self.cargar_reservas()
            except Exception as e:
                messagebox.showerror("Error", f"Error al actualizar: {e}")
            finally:
                cursor.close()
                conn.close()
                
        ttk.Button(edit_win, text="Guardar", command=guardar_cambios).pack(pady=10)
