"""
Repositorio (CRUD) consolidado para la entidad Employee.
Hereda de BaseCRUD para las operaciones genéricas.
"""
from typing import Dict, Any, Optional, List
from .base_crud import BaseCRUD
from ..common.db import BaseDAO 
import logging

logger = logging.getLogger(__name__)

class EmployeeCRUD(BaseCRUD):
    """Implementa operaciones de acceso a datos para empleados."""

    table_name = "employees"
    primary_key = "employee_id"
    # CRÍTICO: Incluye 'rol' y 'department_id' para diferenciar administradores y asignar deptos
    columns = ("employee_id", "username", "password", "rol", "department_id", "created_at", "updated_at")

    def create(self, username: str, password: str, rol: str = 'employee', department_id: int = None) -> bool:
        """Create (C) - Inserta un nuevo empleado (o admin)."""
        
        # 1. Verificar si el nombre de usuario ya existe
        if self.get_by_username(username):
            logger.warning(f"Intento de registro fallido: el usuario '{username}' ya existe.")
            return False

        # 2. Inserción
        # La contraseña ya viene hasheada desde AuthService
        if department_id is not None:
            query = "INSERT INTO employees (username, password, rol, department_id) VALUES (%s, %s, %s, %s)"
            params = (username, password, rol, department_id)
        else:
            query = "INSERT INTO employees (username, password, rol) VALUES (%s, %s, %s)"
            params = (username, password, rol)

        return BaseDAO.execute_update(query, params)

    def update(self, employee_id: int, **kwargs) -> bool:
        """Update (U) - Actualiza campos del empleado."""
        
        # Este método usa la misma lógica que el antiguo employee_update.py
        update_fields = []
        params = []
        # Permite actualizar username, password, rol y department_id
        valid_fields = ('username', 'password', 'rol', 'department_id')

        for key, value in kwargs.items():
            if key in valid_fields and value is not None:
                update_fields.append(f"{key} = %s")
                params.append(value)

        if not update_fields:
            return False  # No hay nada que actualizar

        # Agrega el ID a los parámetros y ejecuta
        params.append(employee_id)
        
        # Añade la actualización de updated_at si existe en la tabla
        update_fields.append("updated_at = NOW()") 
        
        query = f"UPDATE employees SET {', '.join(update_fields)} WHERE employee_id = %s"
        return BaseDAO.execute_update(query, tuple(params))
    
    def get_by_username(self, username: str) -> Optional[Dict[str, Any]]:
        """Recupera un empleado (incluida la contraseña y el rol) por su nombre de usuario."""
        # Usa el método estático de BaseDAO para la consulta
        cols = ', '.join(self.columns)
        query = f"SELECT {cols} FROM {self.table_name} WHERE username = %s"
        results = BaseDAO.execute_query(query, (username,))
        
        if not results:
            return None
        # Usa el método de mapeo de BaseCRUD
        return self._map_row_to_dict(results[0])