"""Persistencia de informes."""

from domain.report import Report


class ReportRepository:
    def __init__(self, database):
        self.database = database

    def add(self, report: Report):
        with self.database.connect() as conn:
            cursor = conn.execute(
                "INSERT INTO informe (tipo, fecha, contenido, administrador_id) VALUES (?, ?, ?, ?)",
                (report.type, report.date, report.content, report.administrator_id),
            )
            return cursor.lastrowid

    def list_all(self):
        with self.database.connect() as conn:
            rows = conn.execute("SELECT * FROM informe").fetchall()
            return [dict(row) for row in rows]

    def delete(self, report_id):
        with self.database.connect() as conn:
            cursor = conn.execute(
                "DELETE FROM informe WHERE id = ?", (report_id,)
            )
            return cursor.rowcount
