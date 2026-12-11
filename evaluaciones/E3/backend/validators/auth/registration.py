"""
Validación para registro de usuarios.
"""

from typing import Tuple
from .password import validate_password_strength


def validate_registration_username(username: str) -> Tuple[bool, str]:
    """Valida que el nombre de usuario sea válido para registro."""
    username = username.strip()
    if not username:
        return False, "El nombre de usuario no puede estar vacío."
    if len(username) < 3:
        return False, "El nombre de usuario debe tener al menos 3 caracteres."
    if len(username) > 50:
        return False, "El nombre de usuario no puede exceder 50 caracteres."
    if not username.replace('_', '').replace('.', '').isalnum():
        return False, "El nombre de usuario solo puede contener letras, números, _ y ."
    return True, "Usuario válido"


def validate_registration_password(password: str) -> Tuple[bool, str]:
    """Valida que la contraseña cumpla con los requisitos fuertes."""
    return validate_password_strength(password)
