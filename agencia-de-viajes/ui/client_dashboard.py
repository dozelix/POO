import threading
import tkinter as tk
from tkinter import messagebox, ttk

from PIL import ImageTk
from ui.theme import ACCENT_COLOR, INFO_BG, BUTTON_FONT, ITALIC_FONT


class ClientDashboard(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent)
        self.controller = controller

        top_frame = ttk.Frame(self)
        top_frame.pack(fill="x", padx=20, pady=10)

        label = ttk.Label(top_frame, text="✈ Tu Panel de Viajes", style="Header.TLabel")
        label.pack(side="left")

        logout_button = ttk.Button(top_frame, text="🚪 Salir", command=self.logout)
        logout_button.pack(side="right")

        self.notebook = ttk.Notebook(self)
        self.notebook.pack(fill="both", expand=True, padx=20, pady=10)

        # --- Tab Destinos ---
        self.tab_destinos = ttk.Frame(self.notebook)
        self.notebook.add(self.tab_destinos, text="🌍 Destinos")

        destinos_frame = ttk.LabelFrame(self.tab_destinos, text="🌍 Explora Destinos")
        destinos_frame.pack(pady=10, padx=10, fill="both", expand=True)

        search_frame = ttk.Frame(destinos_frame)
        search_frame.pack(fill="x", padx=5, pady=5)
        ttk.Label(search_frame, text="Buscar Destino:").pack(side="left", padx=(0, 5))
        self.search_entry = ttk.Entry(search_frame)
        self.search_entry.pack(side="left", fill="x", expand=True)
        ttk.Button(search_frame, text="🔍 Buscar", command=self.buscar_destinos).pack(side="left", padx=5)
        ttk.Button(search_frame, text="📋 Ver Todos", command=self.cargar_destinos).pack(side="left")

        cols = ('ID', 'Nombre', 'Descripción', 'Actividades', 'Costo')
        self.tree_destinos = ttk.Treeview(destinos_frame, columns=cols, show='headings')
        for col in cols:
            self.tree_destinos.heading(col, text=col)
            self.tree_destinos.column(col, width=120)
        self.tree_destinos.pack(expand=True, fill='both', padx=5, pady=5)
        self.tree_destinos.bind("<<TreeviewSelect>>", self.on_destino_select)

        # Un formulario para hacer una reserva del destino que hayamos seleccionado en la tabla.
        reserva_frame = ttk.LabelFrame(self.tab_destinos, text="📅 Planifica tu Viaje")
        reserva_frame.pack(pady=10, padx=10, fill="x")

        # Esta etiqueta nos avisara qué destino tenemos seleccionado.
        ttk.Label(reserva_frame, text="Destino Seleccionado:").grid(row=0, column=0, padx=5, pady=5, sticky="w")
        self.destino_label = ttk.Label(reserva_frame, text="Ninguno", font=ITALIC_FONT)
        self.destino_label.grid(row=0, column=1, padx=5, pady=5, sticky="w")

        ttk.Label(reserva_frame, text="Fecha (YYYY-MM-DD):").grid(row=1, column=0, padx=5, pady=5, sticky="w")
        self.fecha_entry = ttk.Entry(reserva_frame)
        self.fecha_entry.grid(row=1, column=1, padx=5, pady=5, sticky="ew")

        ttk.Label(reserva_frame, text="Cantidad de Personas:").grid(row=2, column=0, padx=5, pady=5, sticky="w")
        self.personas_entry = ttk.Entry(reserva_frame)
        self.personas_entry.grid(row=2, column=1, padx=5, pady=5, sticky="ew")
        self.personas_entry.bind("<KeyRelease>", self.actualizar_costo_destino)

        ttk.Label(reserva_frame, text="Costo Total Estimado:").grid(row=3, column=0, padx=5, pady=5, sticky="w")
        self.costo_total_label = ttk.Label(reserva_frame, text="$0", font=BUTTON_FONT, foreground=ACCENT_COLOR)
        self.costo_total_label.grid(row=3, column=1, padx=5, pady=5, sticky="w")

        ttk.Button(reserva_frame, text="✅ Confirmar Reserva", command=self.crear_reserva).grid(row=2, column=2, rowspan=2, padx=20, sticky="ew")

        # --- Panel de Información del País (NUEVO) ---
        self.info_pais_label = ttk.Label(reserva_frame, text="[Info del País]", background=INFO_BG, relief="sunken", anchor="nw", padding=10, width=30)
        self.info_pais_label.grid(row=0, column=3, rowspan=4, padx=10, pady=5, sticky="ns")

        reserva_frame.columnconfigure(1, weight=1)

        # --- Tab Paquetes ---
        self.tab_paquetes = ttk.Frame(self.notebook)
        self.notebook.add(self.tab_paquetes, text="📦 Paquetes")

        paquetes_frame = ttk.LabelFrame(self.tab_paquetes, text="📦 Paquetes Turísticos")
        paquetes_frame.pack(pady=10, padx=10, fill="both", expand=True)

        ttk.Button(paquetes_frame, text="🔄 Actualizar Lista", command=self.cargar_paquetes).pack(anchor="e", padx=5, pady=5)

        # Agregamos 'Descripcion' a las columnas pero la ocultamos con displaycolumns
        cols_p = ('ID', 'Nombre', 'Inicio', 'Fin', 'Cupos', 'Costo', 'Descripcion')
        self.tree_paquetes = ttk.Treeview(paquetes_frame, columns=cols_p, show='headings', displaycolumns=('ID', 'Nombre', 'Inicio', 'Fin', 'Cupos', 'Costo'))

        for col in cols_p:
            if col != 'Descripcion': self.tree_paquetes.heading(col, text=col)
            self.tree_paquetes.column(col, width=100)
        self.tree_paquetes.pack(expand=True, fill='both', padx=5, pady=5)
        self.tree_paquetes.bind("<<TreeviewSelect>>", self.on_paquete_select)

        # Formulario Reserva Paquete
        reserva_p_frame = ttk.LabelFrame(self.tab_paquetes, text="🎫 Reservar Paquete")
        reserva_p_frame.pack(pady=10, padx=10, fill="x")

        ttk.Label(reserva_p_frame, text="Paquete Seleccionado:").grid(row=0, column=0, padx=5, pady=5, sticky="w")
        self.paquete_label = ttk.Label(reserva_p_frame, text="Ninguno", font=ITALIC_FONT)
        self.paquete_label.grid(row=0, column=1, padx=5, pady=5, sticky="w")

        ttk.Label(reserva_p_frame, text="Cantidad de Personas:").grid(row=1, column=0, padx=5, pady=5, sticky="w")
        self.personas_p_entry = ttk.Entry(reserva_p_frame)
        self.personas_p_entry.grid(row=1, column=1, padx=5, pady=5, sticky="ew")
        self.personas_p_entry.bind("<KeyRelease>", self.actualizar_costo_paquete)

        ttk.Label(reserva_p_frame, text="Costo Total Estimado:").grid(row=2, column=0, padx=5, pady=5, sticky="w")
        self.costo_total_p_label = ttk.Label(reserva_p_frame, text="$0", font=BUTTON_FONT, foreground=ACCENT_COLOR)
        self.costo_total_p_label.grid(row=2, column=1, padx=5, pady=5, sticky="w")

        ttk.Button(reserva_p_frame, text="✅ Confirmar Reserva", command=self.crear_reserva_paquete).grid(row=2, column=2, padx=20, sticky="ew")

        # --- Área de Descripción del Paquete ---
        self.paquete_desc_label = ttk.Label(reserva_p_frame, text="Selecciona un paquete para ver detalles.", wraplength=300, justify="left")
        self.paquete_desc_label.grid(row=0, column=3, rowspan=3, padx=10, pady=5, sticky="nw")

        reserva_p_frame.columnconfigure(1, weight=1)
        reserva_p_frame.columnconfigure(3, weight=2)

        # --- Tab Historial ---
        self.tab_historial = ttk.Frame(self.notebook)
        self.notebook.add(self.tab_historial, text="📜 Historial")

        historial_frame = ttk.LabelFrame(self.tab_historial, text="📜 Historial de Viajes")
        historial_frame.pack(pady=10, padx=10, fill="both", expand=True)

        historial_cols = ('ID Reserva', 'Destino', 'Fecha', 'Personas', 'Costo Total')
        self.tree_historial = ttk.Treeview(historial_frame, columns=historial_cols, show='headings')
        for col in historial_cols:
            self.tree_historial.heading(col, text=col)
        self.tree_historial.pack(expand=True, fill='both')

        historial_buttons_frame = ttk.Frame(self.tab_historial)
        historial_buttons_frame.pack(pady=10)
        ttk.Button(historial_buttons_frame, text="🔄 Actualizar", command=self.cargar_historial).pack(side="left", padx=10)
        ttk.Button(historial_buttons_frame, text="❌ Cancelar Reserva", command=self.cancelar_reserva_seleccionada).pack(side="left", padx=10)
        ttk.Button(historial_buttons_frame, text="📂 Exportar CSV", command=self.exportar_historial_csv).pack(side="left", padx=10)

    def on_show(self):
        self.cargar_destinos()
        self.cargar_paquetes()
        self.cargar_historial()

    def cargar_destinos(self):
        for i in self.tree_destinos.get_children():
            self.tree_destinos.delete(i)
        
        destinos = self.controller.destinos_service.obtener_todos_los_destinos()
        for d in destinos:
            self.tree_destinos.insert('', 'end', values=(d.id, d.nombre, d.descripcion, d.actividades, d.costo))

    def cargar_paquetes(self):
        for i in self.tree_paquetes.get_children():
            self.tree_paquetes.delete(i)
        paquetes = self.controller.paquetes_service.obtener_todos_los_paquetes()
        for p in paquetes:
            self.tree_paquetes.insert('', 'end', values=(p.id, p.nombre, p.fecha_inicio, p.fecha_fin, p.cupos, f"${p.costo:,.0f}", p.descripcion))

    def buscar_destinos(self):
        query = self.search_entry.get()
        if not query:
            return
        
        for i in self.tree_destinos.get_children():
            self.tree_destinos.delete(i)
            
        destinos = self.controller.destinos_service.buscar_destinos(query)
        for d in destinos:
            self.tree_destinos.insert('', 'end', values=(d.id, d.nombre, d.descripcion, d.actividades, d.costo))

    def on_destino_select(self, event):
        selected_item = self.tree_destinos.focus()
        if not selected_item: return
        values = self.tree_destinos.item(selected_item, 'values')
        self.destino_label.config(text=f"{values[1]} (ID: {values[0]})")
        
        try:
            self.selected_destino_cost = float(values[4])
        except (ValueError, IndexError):
            self.selected_destino_cost = 0
        self.actualizar_costo_destino()
        
        # Lógica para obtener el país y buscar info
        nombre_completo = values[1] # Ej: "París, Francia"
        if "," in nombre_completo:
            pais = nombre_completo.split(",")[-1].strip()
        else:
            pais = nombre_completo # Caso "Singapur"
            
        self.info_pais_label.config(text="Buscando datos...")
        threading.Thread(target=self.cargar_info_pais_async, args=(pais,), daemon=True).start()

    def cargar_info_pais_async(self, pais):
        exito, info, bandera = self.controller.pais_service.obtener_info_pais(pais)
        
        def actualizar_ui():
            if exito:
                # El servicio devuelve la imagen PIL; aqui se crea el PhotoImage de Tk.
                imagen_tk = ImageTk.PhotoImage(bandera) if bandera is not None else ""
                # compound='bottom' pone la imagen debajo del texto
                self.info_pais_label.config(text=info, image=imagen_tk, compound='bottom')
                self.info_pais_label.image = imagen_tk # Guardar referencia para evitar Garbage Collection
            else:
                self.info_pais_label.config(text=f"No hay datos para:\n{pais}", image='')
        
        self.after(0, actualizar_ui)

    def actualizar_costo_destino(self, event=None):
        if not hasattr(self, 'selected_destino_cost'): return
        try:
            personas = int(self.personas_entry.get())
            total = self.selected_destino_cost * personas
            self.costo_total_label.config(text=f"${total:,.0f}")
        except ValueError:
            self.costo_total_label.config(text="$0")

    def on_paquete_select(self, event):
        selected_item = self.tree_paquetes.focus()
        if not selected_item: return
        values = self.tree_paquetes.item(selected_item, 'values')
        self.paquete_label.config(text=f"{values[1]} (ID: {values[0]})")
        
        try:
            cost_str = str(values[5]).replace('$', '').replace(',', '')
            self.selected_paquete_cost = float(cost_str)
        except (ValueError, IndexError):
            self.selected_paquete_cost = 0
        self.actualizar_costo_paquete()
        
        # Mostrar descripción
        descripcion = values[6] # Índice 6 es la descripción
        self.paquete_desc_label.config(text=descripcion)

    def actualizar_costo_paquete(self, event=None):
        if not hasattr(self, 'selected_paquete_cost'): return
        try:
            personas = int(self.personas_p_entry.get())
            total = self.selected_paquete_cost * personas
            self.costo_total_p_label.config(text=f"${total:,.0f}")
        except ValueError:
            self.costo_total_p_label.config(text="$0")

    def crear_reserva(self):
        # 1. Obtener datos de la UI
        selected_item = self.tree_destinos.focus()
        if not selected_item:
            messagebox.showwarning("Atención", "Por favor, selecciona un destino de la lista.")
            return

        values = self.tree_destinos.item(selected_item, 'values')
        destino_id = values[0]
        fecha = self.fecha_entry.get()
        personas = self.personas_entry.get()
        usuario_id = self.controller.current_user.id

        # 2. Llamar al servicio
        exito, mensaje = self.controller.reserva_service.procesar_reserva_destino(usuario_id, destino_id, fecha, personas)

        if exito:
            messagebox.showinfo("Éxito", mensaje)
            # Opcional: Limpiar campos
            self.fecha_entry.delete(0, tk.END)
            self.personas_entry.delete(0, tk.END)
            self.costo_total_label.config(text="$0")
        else:
            messagebox.showerror("Error", mensaje)

    def crear_reserva_paquete(self):
        selected_item = self.tree_paquetes.focus()
        if not selected_item:
            messagebox.showwarning("Atención", "Por favor, selecciona un paquete de la lista.")
            return

        values = self.tree_paquetes.item(selected_item, 'values')
        paquete_id = values[0]
        personas = self.personas_p_entry.get()
        usuario_id = self.controller.current_user.id

        exito, mensaje = self.controller.paquetes_service.procesar_reserva_paquete(usuario_id, paquete_id, personas)
        if exito:
            messagebox.showinfo("Éxito", mensaje)
            self.personas_p_entry.delete(0, tk.END)
            self.costo_total_p_label.config(text="$0")
            self.cargar_paquetes() # Recargar para ver cupos actualizados
        else:
            messagebox.showerror("Error", mensaje)

    def logout(self):
        self.controller.current_user = None
        self.controller.show_frame("login")

    def cargar_historial(self):
        """Carga las reservas del usuario actual en la tabla."""
        # Limpiar tabla actual
        for i in self.tree_historial.get_children():
            self.tree_historial.delete(i)
            
        if not self.controller.current_user:
            return

        usuario_id = self.controller.current_user.id
        reservas = self.controller.reserva_service.obtener_historial(usuario_id)
        
        # Obtener datos para recálculo de costos (Fix para costo 0)
        all_destinos = self.controller.destinos_service.obtener_todos_los_destinos()
        all_paquetes = self.controller.paquetes_service.obtener_todos_los_paquetes()
        
        # Mapeos para búsqueda rápida
        destinos_map = {d.id: d.costo for d in all_destinos}
        paquetes_map = {p.id: p.costo for p in all_paquetes}
        # Fallback por nombre
        destinos_name_map = {d.nombre: d.costo for d in all_destinos}
        paquetes_name_map = {p.nombre: p.costo for p in all_paquetes}

        for r in reservas:
            costo_final = r.get('costo_total') or 0
            
            # Lógica de corrección si el costo es 0
            if costo_final == 0:
                cantidad = r.get('cantidad_personas', 0)
                costo_unitario = 0
                
                # 1. Intentar por ID
                if r.get('destino_id') in destinos_map:
                    costo_unitario = destinos_map[r['destino_id']]
                elif r.get('paquete_id') in paquetes_map:
                    costo_unitario = paquetes_map[r['paquete_id']]
                
                # 2. Intentar por Nombre (si ID falló)
                if costo_unitario == 0:
                    nombre = r.get('nombre_item')
                    if nombre in destinos_name_map:
                        costo_unitario = destinos_name_map[nombre]
                    elif nombre in paquetes_name_map:
                        costo_unitario = paquetes_name_map[nombre]
                
                costo_final = costo_unitario * cantidad

            # Insertamos los datos obtenidos del repositorio
            self.tree_historial.insert('', 'end', values=(r['id'], r['nombre_item'], r['fecha_reserva'], r['cantidad_personas'], f"${costo_final:,.0f}"))

    def cancelar_reserva_seleccionada(self):
        # Pendiente de implementación
        messagebox.showinfo("Info", "Funcionalidad de cancelar reserva en desarrollo.")

    def exportar_historial_csv(self):
        # Pendiente de implementación
        messagebox.showinfo("Info", "Funcionalidad de exportar a CSV en desarrollo.")

