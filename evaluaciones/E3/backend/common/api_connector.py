"""
Módulo para el manejo de la conectividad HTTP con APIs externas.
Contiene el conector HTTP base y la clase de error de API.
"""

import requests
import logging
from typing import Dict, Any, Optional

logger = logging.getLogger(__name__)


# ----------------------------------------------------------------------
# 1. Clases de Errores
# ----------------------------------------------------------------------

class APIError(Exception):
    """Clase personalizada para errores de API (e.g., HTTP 4xx/5xx)."""
    pass


# ----------------------------------------------------------------------
# 2. Conector HTTP (APIConnector)
# ----------------------------------------------------------------------

class APIConnector:
    """Clase para manejar conexiones HTTP y excepciones (Criterio 3.1.2)"""
    
    @staticmethod
    def get(url: str, timeout: int = 10, api_key: Optional[str] = None) -> Dict[str, Any]:
        """Realiza una solicitud GET y maneja errores de red/HTTP."""
        try:
            headers = {'Authorization': f'Bearer {api_key}'} if api_key else {}
            # Criterio 3.1.2: Implementa librerías para consumo de datos
            response = requests.get(url, headers=headers, timeout=timeout)
            response.raise_for_status()  # Genera HTTPError para 4xx/5xx
            
            # Intenta parsear el JSON. Si falla, el error es capturado abajo.
            return response.json()
            
        except requests.exceptions.HTTPError as e:
            logger.error(f"Error HTTP en {url}: {e}")
            raise APIError(f"Error en la API. Código HTTP: {response.status_code}") from e
        except requests.exceptions.SSLError as e:
            # Intento de reintento con verify=False como solución temporal para problemas de SSL
            logger.warning(f"SSL error al conectar {url}: {e}. Intentando reintento sin verificación SSL.")
            try:
                response = requests.get(url, headers=headers, timeout=timeout, verify=False)
                response.raise_for_status()
                logger.warning(f"Reintento con verify=False successful para {url} (advertencia: SSL no verificado).")
                return response.json()
            except Exception as e2:
                logger.error(f"Reintento falló para {url}: {e2}")
                raise APIError("Error SSL al conectar con la API externa. Verifique su conexión o el certificado.") from e2
        except requests.exceptions.ConnectionError as e:
            logger.error(f"Error de conexión en {url}: {e}")
            raise APIError("No se pudo conectar con el servidor de la API.") from e
        except requests.exceptions.Timeout as e:
            logger.error(f"Tiempo de espera agotado en {url}: {e}")
            raise APIError("La solicitud a la API excedió el tiempo límite.") from e
        except requests.exceptions.RequestException as e:
            logger.error(f"Error de solicitud desconocido en {url}: {e}")
            raise APIError("Error de solicitud inesperado.") from e
        except Exception as e:
            # Captura errores de JSONDecodeError o cualquier otro imprevisto
            logger.error(f"Error inesperado al procesar la respuesta de {url}: {e}")
            raise APIError("Error al procesar la respuesta de la API.") from e