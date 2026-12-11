from typing import Dict, Any, List, Optional
from .base_crud import BaseCRUD
from ..common.db import BaseDAO
from datetime import datetime

class ProjectCRUD(BaseCRUD):
    """Implementa operaciones de acceso a datos para proyectos."""

    table_name = "projects"
    primary_key = "project_id"
    columns = (
        "project_id", "employee_id", "title", "description", "status", 
        "due_date", "created_at", "updated_at"
    )

    def create(
        self,
        title: str,
        description: str,
        due_date: Optional[str] = None,
        status: str = 'por hacer',
        employee_id: Optional[int] = None
    ) -> bool:
        """Create (C) - Crea un nuevo proyecto."""
        
        query = f"""
            INSERT INTO {self.table_name} (
                employee_id, title, description, due_date, status
            )
            VALUES (%s, %s, %s, %s, %s)
        """
        
        return BaseDAO.execute_update(query, (
            employee_id, title, description, due_date, status
        ))

    def update(self, project_id: int, **kwargs) -> bool:
        """Update (U) - Actualiza campos del proyecto."""
        
        update_fields = []
        params = []
        valid_fields = ('title', 'description', 'due_date', 'status', 'employee_id')
        
        for key, value in kwargs.items():
            if key in valid_fields and value is not None:
                update_fields.append(f"{key} = %s")
                params.append(value)

        if not update_fields:
            return False

        params.append(project_id)
        
        update_fields.append("updated_at = NOW()") 
        
        query = f"UPDATE {self.table_name} SET {', '.join(update_fields)} WHERE {self.primary_key} = %s"
        return BaseDAO.execute_update(query, tuple(params))
    
    def get_projects_by_employee(self, employee_id: int) -> List[Dict[str, Any]]:
        """Obtiene todos los proyectos asignados a un empleado (relación 1:N)."""
        
        cols = ', '.join(self.columns)
        query = f"""
            SELECT {cols}
            FROM {self.table_name}
            WHERE employee_id = %s
            ORDER BY due_date ASC
        """
        results = BaseDAO.execute_query(query, (employee_id,))
        if not results:
            return []
            
        return self._map_results_to_list_dict(results)
