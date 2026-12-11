"""Logica de negocio de empleados: valida, crea la entidad y persiste."""

from domain.employee import Employee
from utilities.validation import (
    validate_address,
    validate_age,
    validate_date,
    validate_email,
    validate_id,
    validate_name,
    validate_phone,
    validate_salary,
)


class EmployeeService:
    """Recibe su repositorio por constructor (lo cablea ui/main_window.py)."""

    def __init__(self, repository):
        self.repository = repository

    def _validated_employee(self, name, email, age, address, phone, start_date, salary, department_id):
        validate_name(name)
        validate_email(email)
        age = validate_age(age)
        validate_address(address)
        validate_phone(phone)
        validate_date(start_date)
        # El valor YA validado/convertido es el que se persiste (bug corregido).
        salary = validate_salary(salary)
        department_id = validate_id(department_id, "departamento_id")
        return Employee(name, email, age, address, phone, start_date, salary, department_id)

    def add_employee(self, name, email, age, address, phone, start_date, salary, department_id):
        employee = self._validated_employee(
            name, email, age, address, phone, start_date, salary, department_id
        )
        return self.repository.add(employee)

    def list_employees(self):
        return self.repository.list_all()

    def get_employee_by_id(self, employee_id):
        return self.repository.get_by_id(employee_id)

    def update_employee(self, employee_id, name, email, age, address, phone, start_date, salary, department_id):
        employee = self._validated_employee(
            name, email, age, address, phone, start_date, salary, department_id
        )
        return self.repository.update(employee_id, employee)

    def delete_employee(self, employee_id):
        return self.repository.delete(employee_id)
