import sqlite3
    
class repositorio:
    def __init__(self, db_name="gestion_empleados.db"):
        self.db_name = db_name
        self.crear_tablas()

    def crear_tablas(self):
        with sqlite3.connect(self.db_name) as conn:
            cursor = conn.cursor()

            cursor.execute("""
                CREATE TABLE IF NOT EXISTS empleado(
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    nombre TEXT,
                    direccion TEXT,
                    telefono TEXT,
                    correo TEXT,
                    fecha_inicio TEXT,
                    salario REAL,
                    departamento_id INTEGER
                )
            """)

            cursor.execute("""
                CREATE TABLE IF NOT EXISTS departamento(
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    nombre TEXT,
                    gerente_id INTEGER
                )
            """)

            cursor.execute("""
                CREATE TABLE IF NOT EXISTS proyecto(
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    nombre TEXT,
                    descripcion TEXT,
                    fecha_inicio TEXT
                )
            """)

            cursor.execute("""
                CREATE TABLE IF NOT EXISTS registro_tiempo(
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    fecha TEXT,
                    horas REAL,
                    descripcion TEXT,
                    empleado_id INTEGER,
                    proyecto_id INTEGER
                )
            """)

            cursor.execute("""
                CREATE TABLE IF NOT EXISTS administrador(
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    nombre TEXT,
                    correo TEXT
                )
            """)


            cursor.execute("""
                CREATE TABLE IF NOT EXISTS informe(
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    tipo TEXT,
                    fecha TEXT,
                    contenido TEXT,
                    administrador_id INTEGER
                )
            """)

            conn.commit()

    def db_agregar_empleado(self, nombre, direccion, telefono, correo, fecha_inicio, salario, departamento_id):
        with sqlite3.connect(self.db_name) as conn:
            cursor = conn.cursor()
            cursor.execute("""
                INSERT INTO empleado(nombre, direccion, telefono, correo, fecha_inicio, salario, departamento_id)
                VALUES (?, ?, ?, ?, ?, ?, ?)
            """, (nombre, direccion, telefono, correo, fecha_inicio, salario, departamento_id))
            conn.commit()
            return cursor.lastrowid

    def db_agregar_administrador(self, nombre, correo):
            with sqlite3.connect(self.db_name) as conn:
                cursor = conn.cursor()
                sql = "INSERT INTO administrador (nombre, correo) VALUES (?, ?)"
                cursor.execute(sql, (nombre, correo)) 
                conn.commit()
                return cursor.lastrowid

    def db_agregar_departamento(self, nombre, gerente_id):
        with sqlite3.connect(self.db_name) as conn:
            cursor = conn.cursor()
            cursor.execute("INSERT INTO departamento (nombre, gerente_id) VALUES (?, ?)", (nombre, gerente_id))
            conn.commit()
            return cursor.lastrowid

    def db_obtener_departamentos(self):
        with sqlite3.connect(self.db_name) as conn:
            conn.row_factory = sqlite3.Row
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM departamento")
            return [dict(row) for row in cursor.fetchall()]

    def db_eliminar_departamento(self, departamento_id):
        with sqlite3.connect(self.db_name) as conn:
            cursor = conn.cursor()
            cursor.execute("DELETE FROM departamento WHERE id = ?", (departamento_id,))
            conn.commit()
            return cursor.rowcount

    def db_obtener_empleados(self):
        """Retorna una lista de todos los empleados en la DB."""
        with sqlite3.connect(self.db_name) as conn:
            conn.row_factory = sqlite3.Row  # Permite acceder a los datos por nombre de columna
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM empleado")
            
            # Mapea los resultados a una lista de diccionarios para fácil uso
            return [dict(row) for row in cursor.fetchall()]

    def db_obtener_empleado_por_id(self, empleado_id):
        """Retorna un único empleado por su ID."""
        with sqlite3.connect(self.db_name) as conn:
            conn.row_factory = sqlite3.Row
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM empleado WHERE id = ?", (empleado_id,))
            row = cursor.fetchone()
        return dict(row) if row else None


    def db_actualizar_empleado(self, id, nombre, direccion, telefono, correo, fecha_inicio, salario, departamento_id):
        """Actualiza un registro de Empleado existente por ID."""
        with sqlite3.connect(self.db_name) as conn:
            cursor = conn.cursor()
            sql = """
                UPDATE empleado SET 
                    nombre = ?, 
                    direccion = ?, 
                    telefono = ?, 
                    correo = ?, 
                    fecha_inicio = ?, 
                    salario = ?, 
                    departamento_id = ?
                WHERE id = ?
            """

            cursor.execute(sql, (nombre, direccion, telefono, correo, fecha_inicio, salario, departamento_id, id))
            conn.commit()
            return cursor.rowcount
        
    def db_eliminar_empleado(self, empleado_id):
        with sqlite3.connect(self.db_name) as conn:
            cursor = conn.cursor()
            cursor.execute("DELETE FROM empleado WHERE id = ?", (empleado_id,)) 
            conn.commit()
            return cursor.rowcount

    # Proyecto CRUD
    def db_agregar_proyecto(self, nombre, descripcion, fecha_inicio):
        with sqlite3.connect(self.db_name) as conn:
            cursor = conn.cursor()
            cursor.execute("INSERT INTO proyecto (nombre, descripcion, fecha_inicio) VALUES (?, ?, ?)", (nombre, descripcion, fecha_inicio))
            conn.commit()
            return cursor.lastrowid

    def db_obtener_proyectos(self):
        with sqlite3.connect(self.db_name) as conn:
            conn.row_factory = sqlite3.Row
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM proyecto")
            return [dict(row) for row in cursor.fetchall()]

    def db_eliminar_proyecto(self, proyecto_id):
        with sqlite3.connect(self.db_name) as conn:
            cursor = conn.cursor()
            cursor.execute("DELETE FROM proyecto WHERE id = ?", (proyecto_id,))
            conn.commit()
            return cursor.rowcount

    # Informe CRUD
    def db_agregar_informe(self, tipo, fecha, contenido, administrador_id):
        with sqlite3.connect(self.db_name) as conn:
            cursor = conn.cursor()
            cursor.execute("INSERT INTO informe (tipo, fecha, contenido, administrador_id) VALUES (?, ?, ?, ?)", (tipo, fecha, contenido, administrador_id))
            conn.commit()
            return cursor.lastrowid

    def db_obtener_informes(self):
        with sqlite3.connect(self.db_name) as conn:
            conn.row_factory = sqlite3.Row
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM informe")
            return [dict(row) for row in cursor.fetchall()]

    def db_eliminar_informe(self, informe_id):
        with sqlite3.connect(self.db_name) as conn:
            cursor = conn.cursor()
            cursor.execute("DELETE FROM informe WHERE id = ?", (informe_id,))
            conn.commit()
            return cursor.rowcount

    # Registros de tiempo CRUD
    def db_agregar_registro_tiempo(self, fecha, horas, descripcion, empleado_id, proyecto_id):
        with sqlite3.connect(self.db_name) as conn:
            cursor = conn.cursor()
            cursor.execute(
                "INSERT INTO registro_tiempo (fecha, horas, descripcion, empleado_id, proyecto_id) VALUES (?, ?, ?, ?, ?)",
                (fecha, horas, descripcion, empleado_id, proyecto_id)
            )
            conn.commit()
            return cursor.lastrowid

    def db_obtener_registros_tiempo(self):
        with sqlite3.connect(self.db_name) as conn:
            conn.row_factory = sqlite3.Row
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM registro_tiempo")
            return [dict(row) for row in cursor.fetchall()]

    def db_eliminar_registro_tiempo(self, registro_id):
        with sqlite3.connect(self.db_name) as conn:
            cursor = conn.cursor()
            cursor.execute("DELETE FROM registro_tiempo WHERE id = ?", (registro_id,))
            conn.commit()
            return cursor.rowcount



    def cerrar_conexion(self):
        # No hay una conexión persistente abierta; las conexiones se abren por método.
        # Mantener el método para compatibilidad de API.
        pass
