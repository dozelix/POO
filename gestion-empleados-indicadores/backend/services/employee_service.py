"""
Servicio de gestión de Empleados y generación de Reportes.
Responsable de:
- Lógica CRUD de Empleados.
- Orquestación y cálculo para el Reporte de PROYECTOS.
"""
from typing import List, Dict, Any, Optional
import logging

# Inyección de Dependencias
# Se reemplaza TaskCRUD por ProjectCRUD y se añade DepartmentCRUD
from database import EmployeeCRUD, ProjectCRUD, DepartmentCRUD 

logger = logging.getLogger(__name__)

class EmployeeService:
    """Servicio centralizado para la gestión de empleados y reportes."""

    # Inyección de dependencias: Ahora requiere ProjectCRUD y DepartmentCRUD
    def __init__(self, employee_crud: EmployeeCRUD, project_crud: ProjectCRUD, department_crud: DepartmentCRUD):
        self.employee_crud = employee_crud
        self.project_crud = project_crud
        self.department_crud = department_crud

    # ----------------------------------------------------
    # Lógica CRUD de Empleados
    # ----------------------------------------------------

    def get_all_employees(self) -> List[Dict[str, Any]]:
        """Obtiene la lista de todos los empleados y administradores."""
        # Se asume que el Repositorio de Empleados trae el department_id.
        return self.employee_crud.get_all()

    def get_employee_by_id(self, employee_id: int) -> Optional[Dict[str, Any]]:
        """Obtiene un empleado por ID."""
        return self.employee_crud.get_by_id(employee_id)

    def update_employee(self, employee_id: int, **kwargs) -> bool:
        """Actualiza un empleado, aplicando reglas de negocio si las hubiera."""
        # Lógica para no permitir eliminar el 'rol' del último admin, etc.
        return self.employee_crud.update(employee_id, **kwargs)

    def delete_employee(self, employee_id: int) -> bool:
        """
        Elimina un empleado. 
        NOTA: La lógica de negocio para verificar si tiene proyectos asignados
        debería ir aquí antes de la delegación final al CRUD.
        """
        return self.employee_crud.delete(employee_id)

    # ----------------------------------------------------
    # Lógica de Negocio: Reportes de PROYECTOS
    # ----------------------------------------------------
    
    def get_projects_summary_report(self) -> List[Dict[str, Any]]: # <-- NOMBRE ACTUALIZADO
        """
        Genera un reporte consolidado del estado de los PROYECTOS por empleado.
        """
        summaries = []
        employees_data = self.employee_crud.get_all()
        
        # Obtiene todos los departamentos una sola vez para mapear el ID al nombre
        departments_map = {d['department_id']: d['name'] for d in self.department_crud.get_all()}
        
        for emp in employees_data:
            emp_id = emp.get('employee_id')
            if not emp_id: continue
                
            # 1. Orquestación: Llama al Repositorio de Proyectos
            emp_projects = self.project_crud.get_projects_by_employee(emp_id) # <-- USO DE PROJECT_CRUD
            
            # 2. Lógica de Negocio: Cálculo y Resumen
            total_projects = len(emp_projects)
            # Se usa 'completed' del proyecto (antes tarea)
            completed_projects = sum(1 for proj in emp_projects if proj.get('completed') is True) 
            pending_projects = total_projects - completed_projects
            
            summary = {
                'employee_id': emp_id,
                'username': emp.get('username', 'N/A'),
                'rol': emp.get('rol', 'employee'),
                'department': departments_map.get(emp.get('department_id'), 'No Asignado'), # <-- CAMPO NUEVO
                'total_projects': total_projects, # <-- NOMBRE ACTUALIZADO
                'completed_projects': completed_projects, # <-- NOMBRE ACTUALIZADO
                'pending_projects': pending_projects, # <-- NOMBRE ACTUALIZADO
            }
            summaries.append(summary)
            
        return summaries