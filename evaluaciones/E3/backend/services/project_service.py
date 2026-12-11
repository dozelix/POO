"""
Servicio de gestión de Proyectos.
Responsable de:
- Lógica CRUD de Proyectos.
- Validación de existencia de empleados asignados.
"""
from typing import List, Dict, Any, Optional, Tuple
import logging

# Inyección de Dependencias
from database import ProjectCRUD, EmployeeCRUD
# Asumo que tienes validadores de tareas
# from ..validators.task import validate_task_data 

logger = logging.getLogger(__name__)

class ProjectService:
    """Servicio centralizado para la gestión de proyectos."""

    # Inyección de dependencias: Requiere EmployeeCRUD para validar asignaciones
    def __init__(self, project_crud: ProjectCRUD, employee_crud: EmployeeCRUD):
        self.project_crud = project_crud
        self.employee_crud = employee_crud

    def create_project(self, title: str, description: str, employee_id: int, due_date: Optional[str] = None, status: str = 'por hacer') -> Tuple[bool, str]:
        """Crea un nuevo proyecto, validando que el empleado exista. Usa 'por hacer' por defecto."""

        # 1. Validar que el empleado asignado exista
        if not self.employee_crud.get_by_id(employee_id):
            return False, f"Error: El empleado con ID {employee_id} no existe."

        # 2. (Opcional) Validar datos del proyecto (título, descripción, fecha)
        # is_valid, msg = validate_project_data(title, description, due_date)
        # if not is_valid:
        #     return False, msg

        # 3. Delegación al Repositorio (usar named args para evitar confusiones en el orden)
        success = self.project_crud.create(
            title=title,
            description=description,
            due_date=due_date,
            status=status,
            employee_id=employee_id
        )

        if success:
            return True, "Proyecto creado exitosamente."

        return False, "Error al crear el proyecto en la base de datos."

    def get_project_by_id(self, project_id: int) -> Optional[Dict[str, Any]]:
        """Obtiene un proyecto por ID."""
        return self.project_crud.get_by_id(project_id)

    def get_projects_by_employee(self, employee_id: int) -> List[Dict[str, Any]]:
        """Obtiene todos los proyectos de un empleado específico."""
        return self.project_crud.get_projects_by_employee(employee_id)

    def get_assigned_employees(self, project_id: int) -> List[Dict[str, Any]]:
        """Obtiene la lista de empleados asignados a un proyecto."""
        # Delegar al CRUD
        if hasattr(self.project_crud, 'get_assigned_employees'):
            return self.project_crud.get_assigned_employees(project_id)
        return []

    # Compatibilidad con versiones previas del frontend que usan
    # el nombre singular `get_project_by_employee`.
    def get_project_by_employee(self, employee_id: int) -> List[Dict[str, Any]]:
        """Alias por compatibilidad: llama a get_projects_by_employee."""
        return self.get_projects_by_employee(employee_id)

    def get_all_projects(self) -> List[Dict[str, Any]]:
        """Obtiene todos los proyectos."""
        return self.project_crud.get_all()

    def get_project_employees(self, project_id: int) -> List[Dict[str, Any]]:
        """Obtiene los empleados asignados a un proyecto."""
        return self.project_crud.get_assigned_employees(project_id)

    def update_project(self, project_id: int, **kwargs) -> bool:
        """Actualiza un proyecto existente."""
        # Aquí podría añadirse lógica adicional (e.g., bloquear actualización si ya está finalizado)
        return self.project_crud.update(project_id, **kwargs)

    def delete_project(self, project_id: int) -> bool:
        """Elimina un proyecto por su ID."""
        return self.project_crud.delete(project_id)