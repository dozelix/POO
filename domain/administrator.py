"""Administrador: bono fijo (difiere del bono del empleado)."""

from domain.person import Person


class Administrator(Person):
    FIXED_BONUS = 500_000.00

    def calculate_bonus(self):
        # Polimorfismo: mismo metodo que Employee, resultado distinto.
        return self.FIXED_BONUS
