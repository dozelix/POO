"""
Módulo que contiene los Parsers para transformar la respuesta de una API 
en el objeto de datos IndicatorData (Patrón Strategy).
"""
import logging
import json
from typing import List, Dict, Any
from abc import ABC, abstractmethod
from dataclasses import dataclass
from datetime import datetime

logger = logging.getLogger(__name__)

# ----------------------------------------------------------------------
# 1. Clase de Datos
# ----------------------------------------------------------------------

@dataclass
class IndicatorData:
    """Clase para almacenar datos de indicadores económicos"""
    nombre_indicador: str
    # Fecha del valor del indicador en formato 'YYYY-MM-DD'
    fecha_valor: str
    monto_valor: float
    fecha_consulta: str
    usuario_id: int
    sitio_proveedor: str

# ----------------------------------------------------------------------
# 2. Clase Abstracta Base (Parser)
# ----------------------------------------------------------------------

class IndicatorParserBase(ABC):
    """Clase abstracta base para todos los parsers de API."""
    @abstractmethod
    def parse_response(self, indicator_type: str, raw_data: Dict[str, Any], user_id: int) -> IndicatorData:
        """Convierte la respuesta cruda de la API en IndicatorData."""
        pass

# ----------------------------------------------------------------------
# 3. Parsers Concretos (Strategy)
# ----------------------------------------------------------------------

class MindicadorParser(IndicatorParserBase):
    """Parser para la API de Mindicador (Chile)."""
    
    def parse_response(self, indicator_type: str, raw_data: Dict[str, Any], user_id: int) -> IndicatorData:
        # La API de Mindicador devuelve un objeto con la llave del indicador
        # y dentro, un array 'serie'. Tomamos el primer elemento (el más reciente).
        try:
            serie = raw_data.get('serie')
            if not serie or not isinstance(serie, list) or not serie[0]:
                raise ValueError("Estructura de respuesta inesperada o serie vacía.")
            
            latest_value = serie[0]
            
            # Conversión de fecha y valor
            fecha_valor = latest_value.get('fecha')
            monto_valor = latest_value.get('valor')
            nombre = raw_data.get('nombre')
            
            if not nombre or monto_valor is None or not fecha_valor:
                 raise ValueError("Faltan datos críticos: nombre, valor o fecha.")

            # Normalizar fecha a 'YYYY-MM-DD'
            def _normalize_date(val: str) -> str:
                if not val:
                    raise ValueError("Fecha vacía")
                # Intentar formatos comunes
                fmts = [
                    "%Y-%m-%d",
                    "%Y-%m-%dT%H:%M:%S",
                    "%Y-%m-%dT%H:%M:%S.%fZ",
                    "%Y-%m-%dT%H:%M:%S.%f",
                ]
                # Si viene ya como date ISO (py3.11+), fromisoformat puede parsear
                try:
                    dt = datetime.fromisoformat(val)
                    return dt.date().isoformat()
                except Exception:
                    pass

                for f in fmts:
                    try:
                        dt = datetime.strptime(val, f)
                        return dt.date().isoformat()
                    except Exception:
                        continue

                # Último recurso: truncar a fecha si contiene 'T' y parte antes es YYYY-MM-DD
                if 'T' in val and len(val) >= 10:
                    maybe = val.split('T', 1)[0]
                    try:
                        dt = datetime.strptime(maybe, "%Y-%m-%d")
                        return dt.date().isoformat()
                    except Exception:
                        pass

                raise ValueError(f"Formato de fecha no reconocido: {val}")

            fecha_norm = _normalize_date(fecha_valor)

            # Formato de fecha de consulta
            fecha_consulta = datetime.now().isoformat()

            return IndicatorData(
                nombre_indicador=nombre,
                fecha_valor=fecha_norm,
                monto_valor=float(monto_valor),
                fecha_consulta=fecha_consulta,
                usuario_id=user_id,
                sitio_proveedor="Mindicador.cl"
            )

        except Exception as e:
            logger.error(f"Error al parsear Mindicador: {e}")
            raise ValueError(f"Fallo al procesar los datos recibidos para el indicador {indicator_type}.") from e

class FintualParser(IndicatorParserBase):
    """Parser de ejemplo para otra API (Fintual, ficticia en este contexto)."""
    def parse_response(self, indicator_type: str, raw_data: Dict[str, Any], user_id: int) -> IndicatorData:
        raise NotImplementedError("Fintual Parser no está implementado.")