import sqlite3

from data.database import Database
from data.employee_repository import EmployeeRepository
from domain.employee import Employee

EXPECTED_TABLES = {
    "empleado",
    "departamento",
    "proyecto",
    "registro_tiempo",
    "administrador",
    "informe",
}

# Esquema exacto del codigo original (datos/repositorio.py, ADR-0004).
OLD_SCHEMA = """
CREATE TABLE IF NOT EXISTS empleado(
    id INTEGER PRIMARY KEY AUTOINCREMENT, nombre TEXT, direccion TEXT,
    telefono TEXT, correo TEXT, fecha_inicio TEXT, salario REAL,
    departamento_id INTEGER
);
CREATE TABLE IF NOT EXISTS departamento(
    id INTEGER PRIMARY KEY AUTOINCREMENT, nombre TEXT, gerente_id INTEGER
);
CREATE TABLE IF NOT EXISTS proyecto(
    id INTEGER PRIMARY KEY AUTOINCREMENT, nombre TEXT,
    descripcion TEXT, fecha_inicio TEXT
);
CREATE TABLE IF NOT EXISTS registro_tiempo(
    id INTEGER PRIMARY KEY AUTOINCREMENT, fecha TEXT, horas REAL,
    descripcion TEXT, empleado_id INTEGER, proyecto_id INTEGER
);
CREATE TABLE IF NOT EXISTS administrador(
    id INTEGER PRIMARY KEY AUTOINCREMENT, nombre TEXT, correo TEXT
);
CREATE TABLE IF NOT EXISTS informe(
    id INTEGER PRIMARY KEY AUTOINCREMENT, tipo TEXT, fecha TEXT,
    contenido TEXT, administrador_id INTEGER
);
"""


def table_names(db_path):
    conn = sqlite3.connect(db_path)
    try:
        rows = conn.execute(
            "SELECT name FROM sqlite_master WHERE type='table'"
        ).fetchall()
        return {row[0] for row in rows}
    finally:
        conn.close()


def test_database_creates_all_tables(tmp_path):
    db_path = tmp_path / "nueva.db"
    Database(db_path)
    assert EXPECTED_TABLES <= table_names(db_path)


def test_old_database_keeps_working_without_migration(tmp_path):
    db_path = tmp_path / "antigua.db"
    conn = sqlite3.connect(db_path)
    conn.executescript(OLD_SCHEMA)
    conn.execute(
        "INSERT INTO empleado(nombre, correo, salario) VALUES ('Viejo', 'v@algo.cl', 5)"
    )
    conn.commit()
    conn.close()

    # El codigo nuevo abre la BD antigua tal cual (ADR-0004).
    repo = EmployeeRepository(Database(db_path))
    viejo = repo.get_by_id(1)
    assert viejo["nombre"] == "Viejo"

    new_id = repo.add(
        Employee("Ana", "ana@algo.cl", 30, "Calle Siempre 123", "+56912345678",
                 "2020-01-01", 100000, 1)
    )
    assert repo.get_by_id(new_id)["correo"] == "ana@algo.cl"
