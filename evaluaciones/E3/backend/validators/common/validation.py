"""
Módulo base para validaciones.
"""

from typing import Tuple, Any, Callable, Union
from abc import ABC, abstractmethod
import re

class Validator(ABC):
    """Interfaz base para validadores personalizados."""

    @abstractmethod
    def validate(self, value: Any) -> Tuple[bool, str]:
        """
        Valida un valor y devuelve una tupla con el resultado y mensaje.

        Args:
            value (Any): Valor a validar.

        Returns:
            Tuple[bool, str]: (es válido, mensaje de error o éxito)
        """
        pass

# 🔗 Cadena de validación compuesta
def validation_chain(*validators: Union[Callable[[Any], Tuple[bool, str]], Validator]) -> Callable[[Any], Tuple[bool, str]]:
    """
    Ejecuta una cadena de validadores. Detiene en el primero que falle.

    Args:
        *validators: Lista de funciones o instancias de validadores.

    Returns:
        Callable: Función que valida un valor con todos los validadores.
    """
    def wrapper(value: Any) -> Tuple[bool, str]:
        for validator in validators:
            if isinstance(validator, Validator):
                result = validator.validate(value)
            elif callable(validator):
                result = validator(value)
            else:
                raise TypeError(f"Validator '{validator}' no es invocable ni instancia de Validator.")

            if not isinstance(result, tuple) or len(result) != 2:
                raise TypeError(f"Validator '{validator}' debe retornar una tupla (bool, str), pero retornó: {result}")
            is_valid, message = result
            if not is_valid:
                return False, message
        return True, "Validación exitosa"
    return wrapper

# 📏 Validador de longitud
def length_validator(min_length: int = None, max_length: int = None) -> Callable[[str], Tuple[bool, str]]:
    """
    Valida que la longitud de un string esté dentro de los límites.

    Args:
        min_length (int): Longitud mínima.
        max_length (int): Longitud máxima.

    Returns:
        Callable: Función validadora.
    """
    def validator(value: str) -> Tuple[bool, str]:
        if not isinstance(value, str):
            return False, "El valor debe ser un texto."
        if min_length is not None and len(value) < min_length:
            return False, f"Debe tener al menos {min_length} caracteres."
        if max_length is not None and len(value) > max_length:
            return False, f"No debe exceder {max_length} caracteres."
        return True, "Longitud válida"
    return validator

# 🔤 Validador de patrón (regex)
def pattern_validator(pattern: str, message: str = "Formato inválido") -> Callable[[str], Tuple[bool, str]]:
    """
    Valida que el valor coincida con un patrón regex.

    Args:
        pattern (str): Expresión regular.
        message (str): Mensaje de error si no coincide.

    Returns:
        Callable: Función validadora.
    """
    def validator(value: str) -> Tuple[bool, str]:
        if not isinstance(value, str):
            return False, "El valor debe ser un texto."
        if not re.match(pattern, value):
            return False, message
        return True, "Formato válido"
    return validator
