"""Persistencia de administradores (nombre y correo, como el esquema original)."""

from domain.administrator import Administrator


class AdministratorRepository:
    def __init__(self, database):
        self.database = database

    def add(self, administrator: Administrator):
        with self.database.connect() as conn:
            cursor = conn.execute(
                "INSERT INTO administrador (nombre, correo) VALUES (?, ?)",
                (administrator.name, administrator.email),
            )
            return cursor.lastrowid

    def list_all(self):
        with self.database.connect() as conn:
            rows = conn.execute("SELECT * FROM administrador").fetchall()
            return [dict(row) for row in rows]

    def delete(self, administrator_id):
        with self.database.connect() as conn:
            cursor = conn.execute(
                "DELETE FROM administrador WHERE id = ?", (administrator_id,)
            )
            return cursor.rowcount
