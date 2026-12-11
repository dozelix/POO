"""Logica de negocio de administradores.

El esquema original solo persiste nombre y correo; la edad se exige al
construir la entidad (Person) pero no se guarda en la tabla.
"""

from domain.administrator import Administrator
from utilities.validation import validate_age, validate_email, validate_name


class AdministratorService:
    def __init__(self, repository):
        self.repository = repository

    def add_administrator(self, name, email, age):
        validate_name(name)
        validate_email(email)
        age = validate_age(age)
        return self.repository.add(Administrator(name, email, age))

    def list_administrators(self):
        return self.repository.list_all()

    def delete_administrator(self, administrator_id):
        return self.repository.delete(administrator_id)
