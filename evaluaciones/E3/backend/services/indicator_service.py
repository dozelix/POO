"""
Módulo de Servicio para la lógica de negocio de Indicadores Económicos.
Maneja la orquestación entre el Conector API, el Parser y el CRUD de la DB.
"""
import logging
from typing import Dict, Any, List
from backend.common.api_connector import APIConnector
from backend.parsers.indicator_parser import IndicatorParserBase, IndicatorData
from database import IndicatorCRUD # Importación del CRUD mock

logger = logging.getLogger(__name__)


class IndicatorService:
    """
    Servicio que gestiona la consulta y persistencia de indicadores económicos.
    Utiliza Inyección de Dependencias para la configuración de la API, el Parser 
    y el CRUD de la base de datos.
    """
    
    def __init__(self, api_config: Dict[str, Any], parser: IndicatorParserBase, indicator_crud: IndicatorCRUD):
        self.api_config = api_config
        self.parser = parser
        self.indicator_crud = indicator_crud

    def consult_and_save(self, indicator_type: str, date_or_period: str, user_id: int) -> IndicatorData:
        """
        Consulta la API, parsea la respuesta y guarda el resultado.
        
        :param indicator_type: El tipo de indicador (e.g., 'uf', 'dolar').
        :param date_or_period: Fecha o período a consultar (Mindicador solo usa tipo).
        :param user_id: ID del usuario que realiza la consulta.
        :return: El objeto IndicatorData guardado.
        :raises APIError: Si hay un fallo en la conexión o respuesta HTTP de la API.
        :raises ValueError: Si el parseo de datos falla.
        """
        
        # 1. Construir la URL de la API (Específico para Mindicador: /api/{tipo}/{fecha})
        # Nota: La API de Mindicador ignora la fecha si solo se consulta el indicador.
        base_url = self.api_config.get('base_url')
        timeout = self.api_config.get('timeout', 10)
        api_key = self.api_config.get('key')
        
        url = f"{base_url}/{indicator_type}"
        
        # 2. Realizar la Consulta HTTP
        logger.debug(f"Consultando API: {url}")
        raw_data = APIConnector.get(url=url, timeout=timeout, api_key=api_key)
        
        # 3. Parsear la Respuesta (Patrón Strategy)
        indicator_data = self.parser.parse_response(indicator_type, raw_data, user_id)
        
        # 4. Guardar en la Base de Datos (Persistencia)
        saved = self.indicator_crud.create(
            nombre_indicador=indicator_data.nombre_indicador,
            fecha_valor=indicator_data.fecha_valor,
            monto_valor=indicator_data.monto_valor,
            usuario_id=indicator_data.usuario_id,
            sitio_proveedor=indicator_data.sitio_proveedor
        )
        
        if not saved:
            logger.warning(f"Error al registrar el indicador {indicator_type} en la DB.")
            
        return indicator_data
    
    def get_history(self) -> List[Dict[str, Any]]:
        """Recupera el historial de consultas guardadas en la DB."""
        return self.indicator_crud.get_all()