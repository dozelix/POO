"""
Inicializar la base de datos automáticamente.
"""
import logging
import re

import bcrypt
import mysql.connector
from mysql.connector import Error

import config
from seed_data import DEPARTMENTS, DEMO_EMPLOYEES, DEMO_PROJECTS

DB_CONFIG = config.DB_CONFIG

logging.basicConfig(level=logging.INFO, format='%(asctime)s [%(levelname)s] %(message)s')
logger = logging.getLogger(__name__)

# Los nombres de BD/usuario van interpolados en DDL (no admiten parametros):
# solo se aceptan identificadores simples, sin espacios ni puntuacion rara.
_SQL_ID_RE = re.compile(r"^[A-Za-z0-9_]+$")
_SQL_USER_RE = re.compile(r"^[A-Za-z0-9_.-]+$")


def _literal_sql(valor):
    """Escapa un valor como literal string SQL entrecomillado."""
    texto = str(valor or "").replace("\\", "\\\\").replace("'", "\\'")
    return f"'{texto}'"


def _connect_with_app_user():
    """Conectar con app_user."""
    try:
        conn = mysql.connector.connect(**DB_CONFIG)
        return conn
    except Error:
        return None


def setup_database():
    """Crear BD y usuario (BD primero, luego usuario con root)."""
    # Si ya podemos conectar con el usuario de la app, nada que hacer
    conn_existente = _connect_with_app_user()
    if conn_existente:
        logger.info(f"✓ Usuario '{DB_CONFIG['user']}' conectado.")
        conn_existente.close()
        return True

    logger.info(f"Creando base de datos y usuario para '{DB_CONFIG['user']}'...")

    db = DB_CONFIG.get('database')
    user = DB_CONFIG.get('user')
    pwd = DB_CONFIG.get('password')

    if not _SQL_ID_RE.fullmatch(str(db or "")) or not _SQL_USER_RE.fullmatch(str(user or "")):
        logger.error(f"Nombre de BD/usuario invalido en la configuracion: {db!r} / {user!r}")
        return False

    statements = [
        f"CREATE DATABASE IF NOT EXISTS {db} CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;",
        f"CREATE USER IF NOT EXISTS {_literal_sql(user)}@'localhost' IDENTIFIED BY {_literal_sql(pwd)};",
        f"GRANT ALL PRIVILEGES ON {db}.* TO {_literal_sql(user)}@'localhost';",
        "FLUSH PRIVILEGES;"
    ]

    admin_user = config.MYSQL_ADMIN_USER
    admin_pwd = config.MYSQL_ADMIN_PASSWORD

    try:
        admin_conn = mysql.connector.connect(
            host=DB_CONFIG.get('host', 'localhost'),
            user=admin_user,
            password=admin_pwd,
            port=DB_CONFIG.get('port', 3306)
        )
        cursor = admin_conn.cursor()
        for stmt in statements:
            cursor.execute(stmt)
        admin_conn.commit()
        cursor.close()
        admin_conn.close()
        logger.info("✓ Base de datos y usuario creados (via mysql.connector usando root).")
        return True
    except Exception as e:
        logger.error(f"Falló la creación de BD/usuario: {e}")
        return False

def create_tables():
    """Crear tablas."""
    try:
        conn = mysql.connector.connect(**DB_CONFIG)
        cursor = conn.cursor()

        # TABLA: departments
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS departments (
                department_id INT AUTO_INCREMENT PRIMARY KEY,
                name VARCHAR(255) NOT NULL UNIQUE,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP
            ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4
        ''')

        # TABLA: employees
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS employees (
                employee_id INT AUTO_INCREMENT PRIMARY KEY,
                username VARCHAR(255) UNIQUE NOT NULL,
                password VARCHAR(255) NOT NULL,
                rol ENUM('employee', 'admin') DEFAULT 'employee',
                department_id INT NULL,
                is_active TINYINT(1) DEFAULT 1,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
                FOREIGN KEY (department_id) REFERENCES departments(department_id)
            ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4
        ''')

        # TABLA: projects (1:N - un empleado puede tener muchos proyectos)
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS projects (
                project_id INT AUTO_INCREMENT PRIMARY KEY,
                employee_id INT NOT NULL,
                title VARCHAR(255) NOT NULL,
                description TEXT,
                status VARCHAR(50) DEFAULT 'por hacer',
                due_date DATE,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
                KEY idx_employee_id (employee_id),
                FOREIGN KEY (employee_id) REFERENCES employees(employee_id) ON DELETE CASCADE
            ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4
        ''')

        cursor.execute('''
            CREATE TABLE IF NOT EXISTS economic_indicators (
                indicator_id INT AUTO_INCREMENT PRIMARY KEY,
                nombre_indicador VARCHAR(100) NOT NULL,
                fecha_valor DATE,
                monto_valor DECIMAL(18,6),
                fecha_consulta DATETIME,
                usuario_id INT DEFAULT NULL,
                sitio_proveedor VARCHAR(100),
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4
        ''')

        # Migración: Eliminar UNIQUE si existe en tabla anterior
        try:
            cursor.execute("ALTER TABLE projects DROP INDEX employee_id")
        except Error:
            pass

        conn.commit()
        cursor.close()
        conn.close()
        logger.info("✓ Tablas creadas.")
        return True

    except Error as e:
        logger.error(f"Error: {e}")
        return False


def insert_demo_data():
    """Insertar datos de demo: 10 empleados y 5 proyectos."""
    try:
        conn = mysql.connector.connect(**DB_CONFIG)
        cursor = conn.cursor()

        cursor.execute("SELECT COUNT(*) FROM employees")
        row = cursor.fetchone()
        if row and row[0] > 0:
            logger.info("Ya existen datos.")
            cursor.close()
            conn.close()
            return True

        # Crear departamentos (datos demo en seed_data.py)
        departments = DEPARTMENTS
        for dept in departments:
            cursor.execute("INSERT INTO departments (name) VALUES (%s)", (dept,))

        # Crear 10 empleados (incluyendo admin y beel)
        employees_data = DEMO_EMPLOYEES

        employee_ids = {}
        for username, password, rol, dept_name in employees_data:
            pwd_hash = bcrypt.hashpw(password.encode(), bcrypt.gensalt()).decode()
            
            # Obtener department_id
            cursor.execute("SELECT department_id FROM departments WHERE name = %s", (dept_name,))
            dept_result = cursor.fetchone()
            dept_id = dept_result[0] if dept_result and len(dept_result) > 0 else None
            
            cursor.execute(
                "INSERT INTO employees (username, password, rol, department_id) VALUES (%s, %s, %s, %s)",
                (username, pwd_hash, rol, dept_id)
            )
            
            cursor.execute("SELECT employee_id FROM employees WHERE username = %s", (username,))
            emp_row = cursor.fetchone()
            emp_id = emp_row[0] if emp_row and len(emp_row) > 0 else None
            employee_ids[username] = emp_id

        # Crear 5 proyectos (1:N - cada uno asignado a un empleado)
        projects_data = DEMO_PROJECTS

        for username, title, description, due_date, status in projects_data:
            emp_id = employee_ids.get(username)
            cursor.execute(
                "INSERT INTO projects (employee_id, title, description, due_date, status) VALUES (%s, %s, %s, %s, %s)",
                (emp_id, title, description, due_date, status)
            )

        conn.commit()
        cursor.close()
        conn.close()
        logger.info("✓ Datos insertados (10 empleados, 5 proyectos).")
        return True

    except Error as e:
        logger.error(f"Error: {e}")
        return False


def init_database():
    """Inicializar BD."""
    logger.info("=" * 60)
    logger.info("INICIALIZANDO BASE DE DATOS")
    logger.info("=" * 60)

    if not setup_database() or not create_tables():
        return False

    insert_demo_data()

    logger.info("✓ BD LISTA")
    return True


if __name__ == "__main__":
    init_database()
