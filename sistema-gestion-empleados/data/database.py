"""Unica puerta a SQLite: conexiones cortas y creacion de tablas.

El esquema conserva nombres de tablas/columnas del codigo original
(ADR-0004): una BD antigua funciona sin migracion.
"""

import sqlite3
from contextlib import contextmanager


class Database:
    SCHEMA = """
        CREATE TABLE IF NOT EXISTS empleado(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT,
            direccion TEXT,
            telefono TEXT,
            correo TEXT,
            fecha_inicio TEXT,
            salario REAL,
            departamento_id INTEGER
        );
        CREATE TABLE IF NOT EXISTS departamento(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT,
            gerente_id INTEGER
        );
        CREATE TABLE IF NOT EXISTS proyecto(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT,
            descripcion TEXT,
            fecha_inicio TEXT
        );
        CREATE TABLE IF NOT EXISTS registro_tiempo(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            fecha TEXT,
            horas REAL,
            descripcion TEXT,
            empleado_id INTEGER,
            proyecto_id INTEGER
        );
        CREATE TABLE IF NOT EXISTS administrador(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT,
            correo TEXT
        );
        CREATE TABLE IF NOT EXISTS informe(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            tipo TEXT,
            fecha TEXT,
            contenido TEXT,
            administrador_id INTEGER
        );
    """

    def __init__(self, db_path):
        self.db_path = str(db_path)
        self.create_tables()

    @contextmanager
    def connect(self):
        """Abre conexion, commitea al salir bien y siempre la cierra."""
        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row
        try:
            yield conn
            conn.commit()
        except Exception:
            conn.rollback()
            raise
        finally:
            conn.close()

    def create_tables(self):
        with self.connect() as conn:
            conn.executescript(self.SCHEMA)
