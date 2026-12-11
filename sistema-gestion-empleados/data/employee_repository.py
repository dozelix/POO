"""Persistencia de empleados."""

from domain.employee import Employee


class EmployeeRepository:
    def __init__(self, database):
        self.database = database

    def add(self, employee: Employee):
        with self.database.connect() as conn:
            cursor = conn.execute(
                """
                INSERT INTO empleado(nombre, direccion, telefono, correo, fecha_inicio, salario, departamento_id)
                VALUES (?, ?, ?, ?, ?, ?, ?)
                """,
                (
                    employee.name,
                    employee.address,
                    employee.phone,
                    employee.email,
                    employee.start_date,
                    employee.salary,
                    employee.department_id,
                ),
            )
            return cursor.lastrowid

    def list_all(self):
        with self.database.connect() as conn:
            rows = conn.execute("SELECT * FROM empleado").fetchall()
            return [dict(row) for row in rows]

    def get_by_id(self, employee_id):
        with self.database.connect() as conn:
            row = conn.execute(
                "SELECT * FROM empleado WHERE id = ?", (employee_id,)
            ).fetchone()
            return dict(row) if row else None

    def update(self, employee_id, employee: Employee):
        with self.database.connect() as conn:
            cursor = conn.execute(
                """
                UPDATE empleado SET
                    nombre = ?, direccion = ?, telefono = ?, correo = ?,
                    fecha_inicio = ?, salario = ?, departamento_id = ?
                WHERE id = ?
                """,
                (
                    employee.name,
                    employee.address,
                    employee.phone,
                    employee.email,
                    employee.start_date,
                    employee.salary,
                    employee.department_id,
                    employee_id,
                ),
            )
            return cursor.rowcount

    def delete(self, employee_id):
        with self.database.connect() as conn:
            cursor = conn.execute(
                "DELETE FROM empleado WHERE id = ?", (employee_id,)
            )
            return cursor.rowcount
