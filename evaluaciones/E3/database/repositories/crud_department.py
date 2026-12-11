# database/repositories/crud_department.py
"""
Repositorio (CRUD) consolidado para la entidad Department.
"""
from typing import Dict, Any, Optional, List
from .base_crud import BaseCRUD
from ..common.db import BaseDAO
import logging

logger = logging.getLogger(__name__)

class DepartmentCRUD(BaseCRUD):
    """Implementa operaciones de acceso a datos para departamentos."""

    # Configuración de metadatos de la tabla
    table_name = "departments"
    primary_key = "department_id"
    # Se asume que la tabla 'departments' tiene al menos estas columnas
    columns = ("department_id", "name", "created_at", "updated_at") 

    def create(self, name: str) -> bool:
        """Create (C) - Inserta un nuevo departamento."""
        # NOTA: En la práctica, se debería verificar si el nombre ya existe antes de insertar.
        query = f"INSERT INTO {self.table_name} (name) VALUES (%s)"
        return BaseDAO.execute_update(query, (name,))

    def update(self, department_id: int, name: Optional[str] = None) -> bool:
        """Update (U) - Actualiza el nombre de un departamento."""
        
        if not name:
            return False
        
        query = f"UPDATE {self.table_name} SET name = %s, updated_at = NOW() WHERE {self.primary_key} = %s"
        return BaseDAO.execute_update(query, (name, department_id))

    # Los métodos get_all, get_by_id y delete se heredan de BaseCRUD
    # Se puede agregar aquí cualquier consulta específica de departamento si fuera necesaria.