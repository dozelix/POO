"""Persistencia de departamentos."""

from domain.department import Department


class DepartmentRepository:
    def __init__(self, database):
        self.database = database

    def add(self, department: Department):
        with self.database.connect() as conn:
            cursor = conn.execute(
                "INSERT INTO departamento (nombre, gerente_id) VALUES (?, ?)",
                (department.name, department.manager_id),
            )
            return cursor.lastrowid

    def list_all(self):
        with self.database.connect() as conn:
            rows = conn.execute("SELECT * FROM departamento").fetchall()
            return [dict(row) for row in rows]

    def delete(self, department_id):
        with self.database.connect() as conn:
            cursor = conn.execute(
                "DELETE FROM departamento WHERE id = ?", (department_id,)
            )
            return cursor.rowcount
