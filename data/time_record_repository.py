"""Persistencia de registros de tiempo."""

from domain.time_record import TimeRecord


class TimeRecordRepository:
    def __init__(self, database):
        self.database = database

    def add(self, time_record: TimeRecord):
        with self.database.connect() as conn:
            cursor = conn.execute(
                "INSERT INTO registro_tiempo (fecha, horas, descripcion, empleado_id, proyecto_id) VALUES (?, ?, ?, ?, ?)",
                (
                    time_record.date,
                    time_record.hours,
                    time_record.description,
                    time_record.employee_id,
                    time_record.project_id,
                ),
            )
            return cursor.lastrowid

    def list_all(self):
        with self.database.connect() as conn:
            rows = conn.execute("SELECT * FROM registro_tiempo").fetchall()
            return [dict(row) for row in rows]

    def delete(self, record_id):
        with self.database.connect() as conn:
            cursor = conn.execute(
                "DELETE FROM registro_tiempo WHERE id = ?", (record_id,)
            )
            return cursor.rowcount
