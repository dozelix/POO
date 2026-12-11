# backend/services/department_service.py

from typing import List, Dict, Any, Optional
import logging
from database import DepartmentCRUD
from database import EmployeeCRUD # Se necesita para la verificación antes de eliminar

logger = logging.getLogger(__name__)

class DepartmentService:
    """Servicio de gestión de departamentos."""

    def __init__(self, department_crud: DepartmentCRUD, employee_crud: EmployeeCRUD):
        # Inyección de dependencias
        self.department_crud = department_crud
        self.employee_crud = employee_crud

    def create_department(self, name: str) -> bool:
        """Crea un nuevo departamento."""
        # Podrías añadir lógica de negocio aquí, como validar si ya existe un departamento con ese nombre.
        return self.department_crud.create(name)

    def get_all_departments(self) -> List[Dict[str, Any]]:
        """Obtiene todos los departamentos."""
        return self.department_crud.get_all()

    def get_department_by_id(self, department_id: int) -> Optional[Dict[str, Any]]:
        """Obtiene un departamento por ID."""
        return self.department_crud.get_by_id(department_id)
        
    def update_department(self, department_id: int, name: str) -> bool:
        """Actualiza el nombre de un departamento."""
        return self.department_crud.update(department_id, name=name)

    def delete_department(self, department_id: int) -> bool:
        """
        Elimina un departamento. 
        Lógica de Negocio CRÍTICA: Verifica si hay empleados asignados primero.
        """
        # 1. Orquestación: Buscar empleados
        all_employees = self.employee_crud.get_all()
        
        # 2. Lógica de Negocio: Verificar si algún empleado pertenece al departamento
        employees_in_dept = [
            emp for emp in all_employees 
            if emp.get('department_id') == department_id
        ]
        
        if employees_in_dept:
            logger.warning(f"No se puede eliminar el Dept ID {department_id}: {len(employees_in_dept)} empleados asignados.")
            # En la capa de presentación (GUI), se debería mostrar este mensaje
            # Aquí, retornamos False y dejamos que el controlador lo maneje.
            return False 
            
        # 3. Delegación: Si no hay dependencias, se elimina
        return self.department_crud.delete(department_id)