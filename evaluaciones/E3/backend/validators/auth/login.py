"""
Validación para login de usuarios.
"""

from typing import Tuple


def validate_login_username(username: str) -> Tuple[bool, str]:
    """Valida que el nombre de usuario tenga un formato válido."""
    username = username.strip()
    if not username:
        return False, "El nombre de usuario no puede estar vacío."
    if len(username) < 3:
        return False, "El nombre de usuario debe tener al menos 3 caracteres."
    if len(username) > 50:
        return False, "El nombre de usuario no puede exceder 50 caracteres."
    return True, "Usuario válido"


def validate_login_password(password: str) -> Tuple[bool, str]:
    """Valida que la contraseña no esté vacía."""
    if not password:
        return False, "La contraseña no puede estar vacía."
    return True, "Contraseña válida"
