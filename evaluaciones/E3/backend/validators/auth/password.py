"""
Validador de contraseñas con requisitos fuertes.
Utiliza password-validator para aplicar reglas de seguridad.
"""

from password_validator import PasswordValidator
from typing import Tuple


def create_password_validator():
    """Crea un validador de contraseñas con requisitos fuertes."""
    schema = PasswordValidator()
    
    # Requisitos fuertes
    schema.min(8)  # Mínimo 8 caracteres
    schema.max(128)  # Máximo 128 caracteres
    schema.has().uppercase()  # Al menos una mayúscula
    schema.has().lowercase()  # Al menos una minúscula
    schema.has().digits()  # Al menos un dígito
    schema.has().no().spaces()  # Sin espacios
    
    return schema


# Instancia global del validador
password_schema = create_password_validator()


def validate_password_strength(password: str) -> Tuple[bool, str]:
    """
    Valida que una contraseña cumple con los requisitos de seguridad.
    
    Requisitos:
    - Mínimo 8 caracteres
    - Al menos una mayúscula (A-Z)
    - Al menos una minúscula (a-z)
    - Al menos un dígito (0-9)
    - Sin espacios
    
    Returns:
        Tuple[bool, str]: (es_válida, mensaje)
    """
    if not password:
        return False, "La contraseña no puede estar vacía."
    
    if not password_schema.validate(password):
        return False, (
            "La contraseña debe cumplir estos requisitos:\n"
            "• Mínimo 8 caracteres\n"
            "• Al menos una mayúscula (A-Z)\n"
            "• Al menos una minúscula (a-z)\n"
            "• Al menos un dígito (0-9)\n"
            "• Sin espacios"
        )
    
    return True, "Contraseña válida"
