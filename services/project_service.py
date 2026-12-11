"""Logica de negocio de proyectos."""

from domain.project import Project
from utilities.validation import validate_date, validate_description, validate_name


class ProjectService:
    def __init__(self, repository):
        self.repository = repository

    def add_project(self, name, description, start_date):
        validate_name(name)
        validate_description(description)
        validate_date(start_date)
        return self.repository.add(Project(name, description, start_date))

    def list_projects(self):
        return self.repository.list_all()

    def delete_project(self, project_id):
        return self.repository.delete(project_id)
