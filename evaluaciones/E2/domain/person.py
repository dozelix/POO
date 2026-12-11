"""Persona: clase base de Employee y Administrator."""

from abc import ABC, abstractmethod


class Person(ABC):
    """Nombre, correo y edad (18+). El bono se define en cada subclase."""

    def __init__(self, name, email, age):
        self.name = name
        self.email = email
        self.age = age  # pasa por el setter validador

    @property
    def age(self):
        return self._age

    @age.setter
    def age(self, value):
        try:
            age = int(value)
        except (TypeError, ValueError):
            raise ValueError("La edad debe ser un número entero válido.")
        if isinstance(value, float) and not value.is_integer():
            raise ValueError("La edad debe ser un número entero válido.")
        if age < 18:
            raise ValueError("No puede ser menor de edad")
        self._age = age

    @abstractmethod
    def calculate_bonus(self):
        """Bono segun la subclase (polimorfismo)."""

    def show_info(self):
        return f"Nombre: {self.name}, Correo: {self.email}, Edad: {self._age}"
