"""
Servicio de autenticación (Login/Registro).
Responsable de la lógica de negocio de seguridad:
- Hashing de contraseñas.
- Validación de credenciales.
- Búsqueda unificada en la única tabla 'employees'.
"""
import bcrypt
import logging
from typing import Optional, Dict, Any, Tuple

# Inyección de Dependencias
from database import EmployeeCRUD 
# ELIMINADO: from database import AdminCRUD 

# Lógica de Negocio (Validadores)
from ..validators.auth.login import validate_login_username, validate_login_password
from ..validators.auth.registration import (
    validate_registration_username,
    validate_registration_password
)

logger = logging.getLogger(__name__)

class AuthService:
    """Servicio centralizado para autenticación y gestión de credenciales."""

    # Inyección de dependencias: SOLO EmployeeCRUD es necesario
    def __init__(self, employee_crud: EmployeeCRUD):
        self.employee_crud = employee_crud

    def authenticate(self, username: str, password: str) -> Optional[Dict[str, Any]]:
        """Autentica al usuario (empleado o admin)."""
        
        # 1. Lógica de Negocio: Validación de formato (LANZA ValueError en caso de error)
        is_valid_username, username_msg = validate_login_username(username)
        if not is_valid_username:
            raise ValueError(username_msg)
        
        # Validación de contraseña
        is_valid_password, password_msg = validate_login_password(password)
        if not is_valid_password:
            raise ValueError(password_msg)
        
        # 2. Orquestación: Buscar en el Repositorio de Empleados
        user_row = self.employee_crud.get_by_username(username) 
        
        if user_row:
            # 3. Lógica de Negocio: Verificación de Contraseña
            hashed_password_from_db = user_row['password'].encode()
            
            if bcrypt.checkpw(password.encode(), hashed_password_from_db):
                # Devuelve los datos del usuario, incluyendo el ROL
                return {
                    "id": user_row['employee_id'],
                    "username": user_row['username'],
                    "rol": user_row.get('rol', 'employee') 
                }

        return None

    def register(self, username: str, password: str, department_id: int = None) -> Tuple[bool, str]:
        """Registra un nuevo empleado (por defecto con rol 'employee')."""
        
        # 1. Lógica de Negocio: Validaciones de formato
        is_valid, msg = validate_registration_username(username)
        if not is_valid:
            return False, msg

        is_valid, msg = validate_registration_password(password)
        if not is_valid:
            return False, msg

        # 2. Lógica de Negocio: Hashing
        hashed = bcrypt.hashpw(password.encode(), bcrypt.gensalt()).decode()

        # 3. Delegación al Repositorio (Crea como 'employee' por defecto)
        success = self.employee_crud.create(username, hashed, rol='employee', department_id=department_id)

        if success:
            return True, "Empleado registrado exitosamente."

        return False, "Error al registrar empleado: el nombre de usuario ya está en uso."

    def validate_password(self, password: str) -> Tuple[bool, str]:
        """Valida que la contraseña sea fuerte."""
        is_valid, msg = validate_registration_password(password)
        return is_valid, msg