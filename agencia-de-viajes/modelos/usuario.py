import hashlib
import hmac
from dataclasses import dataclass
from typing import Optional


@dataclass
class Usuario:
    """Usuario del sistema: datos y hashing de contrasena.

    El hash SHA-256 se mantiene por compatibilidad con las bases de datos
    ya sembradas por esta version; migrarlo a un esquema con sal queda
    fuera de este refactor (ver ticket T-010).
    """

    username: str
    password: str  # Contrasena ya hasheada si viene de la DB
    nombre: Optional[str] = None
    apellido: Optional[str] = None
    correo: Optional[str] = None
    id: Optional[int] = None

    @staticmethod
    def hash_password(password):
        """Genera el hash de la contrasena (SHA-256, compatibilidad)."""
        return hashlib.sha256(password.encode("utf-8")).hexdigest()

    @staticmethod
    def verify_password(hashed_password, provided_password):
        """Compara una contrasena dada con el hash almacenado."""
        return hmac.compare_digest(
            hashed_password, Usuario.hash_password(provided_password)
        )
