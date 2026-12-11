"""Validaciones puras: reciben un dato, devuelven el valor convertido
(id, salario, horas, edad) o lanzan ValueError con mensaje en español."""

import re
from datetime import date, datetime


def validate_name(name, min_length=2):
    if not isinstance(name, str) or len(name.strip()) < min_length:
        raise ValueError(
            f"El nombre es obligatorio y debe tener al menos {min_length} caracteres."
        )
    if not re.fullmatch(r"[a-zA-ZáéíóúÁÉÍÓÚñÑ\s]+", name.strip()):
        raise ValueError("El nombre solo puede contener letras y espacios.")


def validate_email(email):
    if not isinstance(email, str) or not email.strip():
        raise ValueError("El correo es obligatorio.")
    if not re.fullmatch(r"[\w\.-]+@[\w\.-]+\.\w+", email.strip()):
        raise ValueError("El correo debe tener un formato válido (ej: usuario@dominio.com).")


def validate_address(address):
    if not isinstance(address, str) or not (5 <= len(address) <= 100):
        raise ValueError("La dirección debe tener entre 5 y 100 caracteres.")


def validate_phone(phone):
    if phone is None:
        raise ValueError("El teléfono es obligatorio.")
    digits = re.sub(r"\D", "", str(phone))
    if not (10 <= len(digits) <= 15):
        raise ValueError("El teléfono debe tener entre 10 y 15 dígitos numéricos.")


def validate_date(value):
    if not isinstance(value, str) or not value.strip():
        raise ValueError("La fecha es obligatoria.")
    try:
        parsed = datetime.strptime(value.strip(), "%Y-%m-%d").date()
    except ValueError:
        raise ValueError("La fecha debe estar en formato YYYY-MM-DD y ser válida.")
    if parsed > date.today():
        raise ValueError("La fecha no puede ser futura.")


def validate_salary(salary):
    if salary is None or (isinstance(salary, str) and salary.strip().lower() in ("", "none")):
        raise ValueError("El salario no puede estar vacío o ser 'none'.")
    if isinstance(salary, bool):
        raise ValueError("El salario debe ser un número decimal válido.")
    try:
        salary_float = float(salary)
    except (TypeError, ValueError):
        raise ValueError("El salario debe ser un número decimal válido.")
    if salary_float <= 0:
        raise ValueError("El salario debe ser un número positivo mayor a 0.")
    return salary_float


def validate_age(age):
    if isinstance(age, bool):
        raise ValueError("La edad debe ser un número entero válido.")
    try:
        age_int = int(age)
    except (TypeError, ValueError):
        raise ValueError("La edad debe ser un número entero válido.")
    if isinstance(age, float) and not age.is_integer():
        raise ValueError("La edad debe ser un número entero válido.")
    if age_int < 18:
        raise ValueError("No puede ser menor de edad.")
    return age_int


def validate_id(value, field_name="ID"):
    if isinstance(value, bool):
        raise ValueError(f"{field_name} debe ser un número entero válido.")
    if isinstance(value, float) and not value.is_integer():
        raise ValueError(f"{field_name} debe ser un número entero válido.")
    try:
        number = int(value)
    except (TypeError, ValueError):
        raise ValueError(f"{field_name} debe ser un número entero válido.")
    if number <= 0:
        raise ValueError(f"{field_name} debe ser un número entero mayor a 0.")
    return number


def validate_description(description, min_length=5):
    if not isinstance(description, str) or len(description.strip()) < min_length:
        raise ValueError(
            f"La descripción es obligatoria y debe tener al menos {min_length} caracteres."
        )


def validate_hours(hours):
    if isinstance(hours, bool):
        raise ValueError("Las horas deben ser un número decimal válido.")
    try:
        hours_float = float(hours)
    except (TypeError, ValueError):
        raise ValueError("Las horas deben ser un número decimal válido.")
    if hours_float <= 0:
        raise ValueError("Las horas deben ser un número positivo.")
    return hours_float
