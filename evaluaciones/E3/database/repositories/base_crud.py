"""
Clase base para todos los Repositorios (CRUD).
Define la interfaz común y la lógica de mapeo de resultados.
"""
from typing import Dict, Any, List, Optional, Tuple
from abc import ABC, abstractmethod
from ..common.db import BaseDAO # Importamos el nuevo DAO

class BaseCRUD(ABC):
    """
    Clase base abstracta para las operaciones CRUD.
    Define las propiedades que toda entidad debe tener y métodos genéricos.
    """

    # Propiedades OBLIGATORIAS que deben ser redefinidas en las subclases
    table_name: str
    primary_key: str
    columns: Tuple[str, ...]

    def __init__(self):
        """Inicialización de BaseCRUD."""
        if not hasattr(self, 'table_name') or not self.table_name:
            raise NotImplementedError("La clase debe definir 'table_name'")
        if not hasattr(self, 'primary_key') or not self.primary_key:
            raise NotImplementedError("La clase debe definir 'primary_key'")
        if not hasattr(self, 'columns') or not self.columns:
            raise NotImplementedError("La clase debe definir 'columns'")

    # ----------------------------------------------------
    # Lógica de Mapeo
    # ----------------------------------------------------

    def _map_row_to_dict(self, row: Tuple) -> Dict[str, Any]:
        """Mapea una tupla de resultado SQL a un diccionario usando 'columns'."""
        if len(row) != len(self.columns):
            # Debería haber un error si las columnas no coinciden, pero se previene
            # Esto puede ocurrir si el SELECT no lista todas las columnas.
            return {}
        
        result_dict = dict(zip(self.columns, row))
        
        # Lógica para convertir 0/1 (TinyINT) a booleanos si es necesario.
        # Esto depende de cómo se definieron las columnas en la subclase (Employee/Task)
        # Por simplicidad, se puede manejar esta conversión en la capa de Servicio si es complejo.
        
        return result_dict

    def _map_results_to_list_dict(self, results: List[Tuple]) -> List[Dict[str, Any]]:
        """Mapea una lista de tuplas de resultados a una lista de diccionarios."""
        return [self._map_row_to_dict(row) for row in results]

    # ----------------------------------------------------
    # Métodos CRUD Genéricos (Usan BaseDAO)
    # ----------------------------------------------------
    
    def get_all(self) -> List[Dict[str, Any]]:
        """Read (R) - Obtiene todos los registros de la tabla."""
        cols = ', '.join(self.columns)
        query = f"SELECT {cols} FROM {self.table_name}"
        
        results = BaseDAO.execute_query(query)
        if results is None:
            return []
        
        return self._map_results_to_list_dict(results)

    def get_by_id(self, pk_value: Any) -> Optional[Dict[str, Any]]:
        """Read (R) - Obtiene un registro por su clave primaria."""
        cols = ', '.join(self.columns)
        query = f"SELECT {cols} FROM {self.table_name} WHERE {self.primary_key} = %s"
        
        results = BaseDAO.execute_query(query, (pk_value,))
        
        if not results:
            return None
            
        return self._map_row_to_dict(results[0])

    def delete(self, pk_value: Any) -> bool:
        """Delete (D) - Elimina un registro por su clave primaria."""
        query = f"DELETE FROM {self.table_name} WHERE {self.primary_key} = %s"
        return BaseDAO.execute_update(query, (pk_value,))

    # ----------------------------------------------------
    # Métodos Abstractos (Deben ser implementados en subclases)
    # ----------------------------------------------------

    @abstractmethod
    def create(self, *args, **kwargs) -> bool:
        """Create (C) - Método abstracto de creación."""
        pass
        
    @abstractmethod
    def update(self, pk_value: Any, *args, **kwargs) -> bool:
        """Update (U) - Método abstracto de actualización."""
        pass