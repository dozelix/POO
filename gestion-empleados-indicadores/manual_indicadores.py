"""Script manual (no es suite pytest): verifica API/parser de indicadores contra la red real.
Correr: python3 manual_indicadores.py ; el exit code es el veredicto.
"""
#!/usr/bin/env python3
"""
Test simple para validar que el servicio de indicadores funciona.
Consulta la API Mindicador (sin BD) para verificar conexión.
"""
import sys
import logging
from backend.common.api_connector import APIConnector
from backend.parsers.indicator_parser import MindicadorParser
from config import API_CONFIG

logging.basicConfig(level=logging.INFO, format='%(asctime)s [%(levelname)s] %(message)s')
logger = logging.getLogger(__name__)

def check_api_connector():
    """Test 1: Conectar a la API Mindicador."""
    logger.info("=" * 60)
    logger.info("TEST 1: Conectar a API Mindicador")
    logger.info("=" * 60)
    
    try:
        url = f"{API_CONFIG['mindicador']['base_url']}/dolar"
        logger.info(f"Consultando: {url}")
        
        response = APIConnector.get(
            url=url,
            timeout=API_CONFIG['mindicador']['timeout'],
            api_key=API_CONFIG['mindicador']['key']
        )
        
        logger.info(f"✓ Respuesta recibida: {type(response)}")
        logger.info(f"✓ Contenido (primeros 200 chars): {str(response)[:200]}")
        return True
    except Exception as e:
        logger.error(f"✗ Falló: {e}")
        return False

def check_parser():
    """Test 2: Parsear respuesta de API."""
    logger.info("=" * 60)
    logger.info("TEST 2: Parsear respuesta de API (Dólar)")
    logger.info("=" * 60)
    
    try:
        parser = MindicadorParser()
        url = f"{API_CONFIG['mindicador']['base_url']}/dolar"
        
        logger.info(f"Consultando y parseando: {url}")
        raw_data = APIConnector.get(
            url=url,
            timeout=API_CONFIG['mindicador']['timeout'],
            api_key=API_CONFIG['mindicador']['key']
        )
        
        indicator_data = parser.parse_response('dolar', raw_data, user_id=1)
        
        logger.info(f"✓ Indicador: {indicator_data.nombre_indicador}")
        logger.info(f"✓ Valor: {indicator_data.monto_valor}")
        logger.info(f"✓ Fecha: {indicator_data.fecha_valor}")
        logger.info(f"✓ Proveedor: {indicator_data.sitio_proveedor}")
        
        return True
    except Exception as e:
        logger.error(f"✗ Falló: {e}")
        import traceback
        traceback.print_exc()
        return False

def check_all_indicators():
    """Test 3: Probar todos los indicadores."""
    logger.info("=" * 60)
    logger.info("TEST 3: Probar todos los indicadores soportados")
    logger.info("=" * 60)
    
    parser = MindicadorParser()
    indicators = ['uf', 'dolar', 'euro', 'ipc', 'utm']
    passed = 0
    failed = 0
    
    for ind in indicators:
        try:
            url = f"{API_CONFIG['mindicador']['base_url']}/{ind}"
            raw_data = APIConnector.get(
                url=url,
                timeout=API_CONFIG['mindicador']['timeout'],
                api_key=API_CONFIG['mindicador']['key']
            )
            indicator_data = parser.parse_response(ind, raw_data, user_id=1)
            logger.info(f"✓ {ind.upper()}: ${indicator_data.monto_valor}")
            passed += 1
        except Exception as e:
            logger.error(f"✗ {ind.upper()}: {e}")
            failed += 1
    
    logger.info(f"\nResultado: {passed}/{len(indicators)} indicadores funcionan")
    return failed == 0

if __name__ == "__main__":
    logger.info("\n" + "=" * 60)
    logger.info("INICIANDO TESTS DE INDICADORES")
    logger.info("=" * 60 + "\n")
    
    test1 = check_api_connector()
    print()
    test2 = check_parser()
    print()
    test3 = check_all_indicators()
    
    logger.info("\n" + "=" * 60)
    if test1 and test2 and test3:
        logger.info("✓ TODOS LOS TESTS PASARON")
        sys.exit(0)
    else:
        logger.info("✗ ALGUNOS TESTS FALLARON")
        sys.exit(1)
    logger.info("=" * 60)
