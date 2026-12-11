import json
import logging
import os
import re
from contextlib import contextmanager

import mysql.connector
from mysql.connector import Error

logger = logging.getLogger(__name__)

def _load_db_config():
    """Lee el archivo 'config.json' para encontrar los datos de acceso a la base de datos (usuario, contraseña, etc.)."""
    try:
        base_dir = os.path.dirname(os.path.abspath(__file__))
        config_path = os.path.join(base_dir, 'config.json')
        with open(config_path, 'r') as f:
            config = json.load(f)
            return config.get('MYSQL_CONFIG')
    except (FileNotFoundError, json.JSONDecodeError) as e:
        logger.error("No se pudo leer config.json: %s", e)
        return None

def crear_conexion():
    """
    Usa la configuración que leímos antes para abrir una 'puerta' a la base de datos y poder hablar con ella.
    """
    config = _load_db_config()
    if not config: return None
    try:
        conexion = mysql.connector.connect(**config)

        if conexion.is_connected():
            # Comentamos esto para que no nos llene la consola de mensajes cada vez que nos conectamos.
            return conexion
    except Error as e:
        logger.error("Error al conectar a MySQL: %s", e)
        return None

@contextmanager
def conexion_db(dictionary=False):
    """Yield (conn, cursor): commitea al salir bien y siempre cierra.

    Si no hay conexion, yield (None, None) para que el llamador use su
    retorno por defecto. La usan los repositorios (via BaseRepository).
    """
    conn = crear_conexion()
    if conn is None:
        yield None, None
        return
    cursor = conn.cursor(dictionary=True) if dictionary else conn.cursor()
    try:
        yield conn, cursor
        conn.commit()
    except Exception:
        conn.rollback()
        raise
    finally:
        cursor.close()
        conn.close()

def crear_tablas_iniciales(conexion):
    """
    Esta función es como un arquitecto: construye las 'estanterías' (tablas) en nuestra base de datos si es que no existen ya.
    """
    cursor = conexion.cursor()
    try:
        # La 'estantería' para guardar los datos de quienes se registran.
        cursor.execute("""
        CREATE TABLE IF NOT EXISTS usuarios (
            id INT AUTO_INCREMENT PRIMARY KEY,
            username VARCHAR(255) NOT NULL, -- Puede ser un apodo o nombre completo
            nombre VARCHAR(100) NOT NULL,
            apellido VARCHAR(100) NOT NULL,
            correo VARCHAR(255) NOT NULL UNIQUE,
            password_hash VARCHAR(255) NOT NULL,
            rol VARCHAR(50) NOT NULL DEFAULT 'cliente', -- Roles: 'cliente', 'admin'
            fecha_registro TIMESTAMP DEFAULT CURRENT_TIMESTAMP 
        )
        """)
        logger.info("Tabla 'usuarios' creada o ya existente.")

        # La 'estantería' para guardar todos los lugares a los que se puede viajar.
        cursor.execute("""
        CREATE TABLE IF NOT EXISTS destinos (
            id INT AUTO_INCREMENT PRIMARY KEY,
            nombre VARCHAR(255) NOT NULL,
            descripcion TEXT,
            actividades TEXT,
            costo INT NOT NULL
        )
        """)
        logger.info("Tabla 'destinos' creada o ya existente.")

        # Aquí guardamos los paquetes, que son como combos de varios destinos.
        cursor.execute("""
        CREATE TABLE IF NOT EXISTS paquetes (
            id INT AUTO_INCREMENT PRIMARY KEY,
            nombre VARCHAR(255) NOT NULL,
            fecha_inicio DATE NOT NULL,
            fecha_fin DATE NOT NULL,
            cupos INT NOT NULL DEFAULT 0,
            costo INT NOT NULL DEFAULT 0,
            descripcion TEXT
        )
        """)
        logger.info("Tabla 'paquetes' creada o ya existente.")

        # Esta es una tabla 'puente'. Sirve para saber qué destinos exactos van dentro de cada paquete.
        cursor.execute("""
        CREATE TABLE IF NOT EXISTS paquete_destinos (
            paquete_id INT NOT NULL,
            destino_id INT NOT NULL,
            PRIMARY KEY (paquete_id, destino_id),
            FOREIGN KEY (paquete_id) REFERENCES paquetes(id) ON DELETE CASCADE,
            FOREIGN KEY (destino_id) REFERENCES destinos(id) ON DELETE CASCADE
        )
        """)
        logger.info("Tabla 'paquete_destinos' creada o ya existente.")

        # Y aquí apuntamos quién ha reservado qué, ya sea un destino suelto o un paquete completo.
        cursor.execute("""
        CREATE TABLE IF NOT EXISTS reservas (
            id INT AUTO_INCREMENT PRIMARY KEY,
            usuario_id INT NOT NULL,
            destino_id INT, -- Puede ser nulo si es una reserva de paquete
            paquete_id INT, -- Puede ser nulo si es una reserva de destino
            fecha_reserva DATE NOT NULL,
            cantidad_personas INT NOT NULL,
            fecha_creacion TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (usuario_id) REFERENCES usuarios(id),
            FOREIGN KEY (destino_id) REFERENCES destinos(id),
            FOREIGN KEY (paquete_id) REFERENCES paquetes(id) ON DELETE CASCADE
        )
        """)
        logger.info("Tabla 'reservas' creada o ya existente.")

        conexion.commit()
    except Error as e:
        logger.error("Error al crear las tablas: %s", e)
    finally:
        cursor.close()

def seed_destinos(conexion):
    """
    Esta función es como un 'semillero'. Si la tabla de destinos está vacía, la llena con datos iniciales
    que saca del archivo 'destinos_data.json' para que la aplicación no empiece a cero.
    """
    cursor = conexion.cursor()
    try:
        # 1. Primero, miramos si la tabla ya tiene algo dentro.
        cursor.execute("SELECT COUNT(*) FROM destinos")
        if cursor.fetchone()[0] > 0:
            logger.info("La tabla 'destinos' ya contiene datos. No se agregaran nuevos.")
            return

        # 2. Si está vacía, leemos el archivo JSON y metemos todos esos destinos en la tabla.
        logger.info("Poblando la tabla 'destinos' con datos iniciales...")
        base_dir = os.path.dirname(os.path.abspath(__file__))
        json_path = os.path.join(base_dir, 'destinos_data.json')
        with open(json_path, 'r', encoding='utf-8') as f:
            destinos = json.load(f)

        query = "INSERT INTO destinos (id, nombre, descripcion, actividades, costo) VALUES (%s, %s, %s, %s, %s)"
        for d in destinos:
            cursor.execute(query, (d['id'], d['nombre'], d['descripcion'], d['actividades'], d['costo']))
        
        conexion.commit()
        logger.info("%s destinos han sido agregados.", len(destinos))

    except (Error, FileNotFoundError, json.JSONDecodeError) as e:
        logger.error("Error al poblar la base de datos: %s", e)
    finally:
        cursor.close()

def seed_paquetes(conexion):
    """
    Igual que seed_destinos: si no hay paquetes, los crea desde
    semillas_paquetes.json (paquetes + relaciones paquete-destino).
    """
    cursor = conexion.cursor()
    try:
        cursor.execute("SELECT COUNT(*) FROM paquetes")
        if cursor.fetchone()[0] > 0:
            logger.info("La tabla 'paquetes' ya contiene datos. No se agregaran nuevos.")
            return

        logger.info("Poblando la tabla 'paquetes' con datos de ejemplo...")
        base_dir = os.path.dirname(os.path.abspath(__file__))
        json_path = os.path.join(base_dir, 'semillas_paquetes.json')
        with open(json_path, 'r', encoding='utf-8') as f:
            datos = json.load(f)

        paquetes = [tuple(p) for p in datos['paquetes']]
        relaciones = [tuple(r) for r in datos['relaciones']]

        cursor.executemany("INSERT INTO paquetes (nombre, fecha_inicio, fecha_fin, cupos, costo, descripcion) VALUES (%s, %s, %s, %s, %s, %s)", paquetes)
        cursor.executemany("INSERT INTO paquete_destinos (paquete_id, destino_id) VALUES (%s, %s)", relaciones)

        conexion.commit()
        logger.info("%s paquetes de ejemplo han sido agregados.", len(paquetes))
    except (Error, FileNotFoundError, json.JSONDecodeError, KeyError, TypeError, ValueError) as e:
        logger.error("Error al poblar la tabla de paquetes: %s", e)
    finally:
        cursor.close()

def inicializar_db_completa():
    """
    Realiza el proceso completo de inicialización:
    1. Crea la base de datos si no existe (conectando primero sin DB).
    2. Crea las tablas.
    3. Carga los datos semilla.
    """
    try:
        db_config = _load_db_config()
        if not db_config:
            logger.error("Configuracion no encontrada en config.json.")
            return False

        # 1. Crear Base de Datos (si no existe)
        db_name = db_config.get('database')
        if not db_name or not re.fullmatch(r"[A-Za-z0-9_]+", str(db_name)):
            logger.error("Nombre de base de datos invalido en config.json: %r", db_name)
            return False
        # Copiamos config para conectar al servidor sin especificar DB
        server_config = db_config.copy()
        if 'database' in server_config:
            del server_config['database']
            
        logger.info("Conectando al servidor MySQL para verificar la BD '%s'...", db_name)
        conn_server = mysql.connector.connect(**server_config)
        cursor = conn_server.cursor()
        cursor.execute(f"CREATE DATABASE IF NOT EXISTS {db_name} CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci")
        cursor.close()
        conn_server.close()
        logger.info("Base de datos '%s' verificada.", db_name)

        # 2. Conectar a la BD específica e inicializar tablas/datos
        conn_db = crear_conexion()
        if conn_db:
            crear_tablas_iniciales(conn_db)
            seed_destinos(conn_db)
            seed_paquetes(conn_db)
            conn_db.close()
            return True
        return False

    except Error as e:
        logger.error("Error durante la inicializacion de la base de datos: %s", e)
        return False

if __name__ == '__main__':
    inicializar_db_completa()
