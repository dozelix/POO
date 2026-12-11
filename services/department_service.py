"""Logica de negocio de departamentos."""

from domain.department import Department
from utilities.validation import validate_id, validate_name


class DepartmentService:
    def __init__(self, repository):
        self.repository = repository

    def add_department(self, name, manager_id):
        validate_name(name)
        manager_id = validate_id(manager_id, "gerente_id")
        return self.repository.add(Department(name, manager_id))

    def list_departments(self):
        return self.repository.list_all()

    def delete_department(self, department_id):
        return self.repository.delete(department_id)
