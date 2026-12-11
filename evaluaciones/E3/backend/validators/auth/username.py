"""
Validador de nombres de usuario.
"""

from typing import Tuple
from ..common.validation import (
    validation_chain,
    length_validator,
    pattern_validator
)

validate_username = validation_chain(
    length_validator(min_length=4),
    pattern_validator(
        pattern=r'^[a-zA-Z0-9]+$',
        message="El nombre de usuario solo puede contener letras y números."
    )
)

