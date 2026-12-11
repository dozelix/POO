"""Persistencia de proyectos."""

from domain.project import Project


class ProjectRepository:
    def __init__(self, database):
        self.database = database

    def add(self, project: Project):
        with self.database.connect() as conn:
            cursor = conn.execute(
                "INSERT INTO proyecto (nombre, descripcion, fecha_inicio) VALUES (?, ?, ?)",
                (project.name, project.description, project.start_date),
            )
            return cursor.lastrowid

    def list_all(self):
        with self.database.connect() as conn:
            rows = conn.execute("SELECT * FROM proyecto").fetchall()
            return [dict(row) for row in rows]

    def delete(self, project_id):
        with self.database.connect() as conn:
            cursor = conn.execute(
                "DELETE FROM proyecto WHERE id = ?", (project_id,)
            )
            return cursor.rowcount
