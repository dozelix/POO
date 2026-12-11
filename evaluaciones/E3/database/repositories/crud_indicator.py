"""
Repositorio (CRUD) para la entidad EconomicIndicator.
Implementa el método CREATE para guardar la data de la API.
Hereda de BaseCRUD.
"""
from typing import Dict, Any, Optional
from .base_crud import BaseCRUD
from ..common.db import BaseDAO
import logging
from datetime import datetime

logger = logging.getLogger(__name__)

class IndicatorCRUD(BaseCRUD):
    """
    Implementa operaciones de acceso a datos para indicadores económicos.
    """

    table_name = "economic_indicators"
    primary_key = "indicator_id"
    # Columnas que coinciden con la tabla de MySQL
    columns = (
        "indicator_id", "nombre_indicador", "fecha_valor", 
        "monto_valor", "fecha_consulta", "usuario_id", 
        "sitio_proveedor", "created_at"
    )

    def create(self, 
               nombre_indicador: str, 
               fecha_valor: str, 
               monto_valor: float, 
               usuario_id: int, 
               sitio_proveedor: str) -> bool:
        """
        Create (C) - Inserta un nuevo registro de indicador económico.
        """
        
        fecha_consulta = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        
        query = f"""
            INSERT INTO {self.table_name} (
                nombre_indicador, fecha_valor, monto_valor, 
                fecha_consulta, usuario_id, sitio_proveedor
            ) 
            VALUES (%s, %s, %s, %s, %s, %s)
        """
        params = (
            nombre_indicador,
            fecha_valor,
            monto_valor,
            fecha_consulta,
            usuario_id,
            sitio_proveedor
        )
        
        return BaseDAO.execute_update(query, params)

    def update(self, pk_value: Any, **kwargs) -> bool:
        raise NotImplementedError("La actualización de indicadores no está soportada.")