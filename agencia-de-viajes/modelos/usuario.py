import hashlib
import hmac
import os
from dataclasses import dataclass
from typing import Optional


@dataclass
class Usuario:
    """Usuario del sistema: datos y hashing de contrasena.

    Hash actual: PBKDF2-HMAC-SHA256 con sal (formato
    `pbkdf2_sha256$<iteraciones>$<sal_hex>$<hash_hex>`). Los hashes
    SHA-256 legados (sin sal) de bases ya sembradas siguen verificando
    para no romper logins de demostracion; el servicio los rehashea al
    primer login exitoso (ver servicio_negocio/usuario_service.py).
    """

    username: str
    password: str  # Contrasena ya hasheada si viene de la DB
    nombre: Optional[str] = None
    apellido: Optional[str] = None
    correo: Optional[str] = None
    id: Optional[int] = None

    ITERACIONES_PBKDF2 = 600_000
    PREFIJO_PBKDF2 = "pbkdf2_sha256"

    @staticmethod
    def hash_password(password):
        """Genera un hash PBKDF2 con sal aleatoria."""
        sal = os.urandom(16)
        derivado = hashlib.pbkdf2_hmac(
            "sha256", password.encode("utf-8"), sal, Usuario.ITERACIONES_PBKDF2
        )
        return (
            f"{Usuario.PREFIJO_PBKDF2}${Usuario.ITERACIONES_PBKDF2}"
            f"${sal.hex()}${derivado.hex()}"
        )

    @staticmethod
    def es_hash_legado(stored):
        """True si el hash guardado es del esquema viejo (SHA-256 sin sal)."""
        return not str(stored).startswith(Usuario.PREFIJO_PBKDF2 + "$")

    @staticmethod
    def verify_password(hashed_password, provided_password):
        """Compara una contrasena dada con el hash almacenado (nuevo o legado)."""
        if Usuario.es_hash_legado(hashed_password):
            legado = hashlib.sha256(provided_password.encode("utf-8")).hexdigest()
            return hmac.compare_digest(str(hashed_password), legado)
        try:
            _prefijo, iteraciones, sal_hex, hash_hex = str(hashed_password).split("$")
            derivado = hashlib.pbkdf2_hmac(
                "sha256",
                provided_password.encode("utf-8"),
                bytes.fromhex(sal_hex),
                int(iteraciones),
            )
            return hmac.compare_digest(derivado, bytes.fromhex(hash_hex))
        except (ValueError, TypeError):
            return False
