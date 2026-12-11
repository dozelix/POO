"""
Inicialización del paquete 'database'
"""

# 1. Importar la clase estática de acceso a datos
from .common.db import BaseDAO

# 2. Importar los Repositorios consolidados
from .repositories.crud_employee import EmployeeCRUD
from .repositories.crud_project import ProjectCRUD  # <-- CORRECCIÓN: Usar ProjectCRUD
from .repositories.crud_department import DepartmentCRUD # <-- ADICIÓN CRÍTICA
from .repositories.crud_indicator import IndicatorCRUD
# Definición de qué se expone cuando se usa 'from database import *'
__all__ = [
    "BaseDAO",
    "EmployeeCRUD",
    "ProjectCRUD",
    "DepartmentCRUD",
    "IndicatorCRUD"
]