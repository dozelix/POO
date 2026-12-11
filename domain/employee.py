"""Empleado: persona con salario y datos laborales."""

from domain.person import Person


class Employee(Person):
    def __init__(self, name, email, age, address, phone, start_date, salary, department_id):
        super().__init__(name, email, age)
        self.address = address
        self.phone = phone
        self.start_date = start_date
        self.department_id = department_id
        self.salary = salary  # pasa por el setter validador

    @property
    def salary(self):
        return self._salary

    @salary.setter
    def salary(self, value):
        if value is None:
            raise ValueError("El salario no puede ser un valor nulo.")
        try:
            salary = float(value)
        except (TypeError, ValueError):
            raise ValueError("El salario debe ser un número válido.")
        if salary <= 0:
            raise ValueError("El salario debe ser positivo.")
        self._salary = salary

    def calculate_bonus(self):
        return self._salary * 0.10

    def show_info(self):
        info = super().show_info()
        return (
            f"{info}, Dirección: {self.address}, Teléfono: {self.phone}, "
            f"Salario: ${self._salary}, Depto ID: {self.department_id}"
        )
