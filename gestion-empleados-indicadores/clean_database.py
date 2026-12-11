"""
Script para limpiar la base de datos (borrar todos los datos).
Útil para resetear y reiniciar con datos de prueba nuevos.
"""
import sys

import mysql.connector
from mysql.connector import Error
import logging
from config import DB_CONFIG

logging.basicConfig(level=logging.INFO, format='%(asctime)s [%(levelname)s] %(message)s')
logger = logging.getLogger(__name__)


def clean_database():
    """Limpia todos los datos de las tablas (sin borrar la estructura)."""
    try:
        conn = mysql.connector.connect(**DB_CONFIG)
        cursor = conn.cursor()
        
        logger.info("Limpiando datos de la base de datos...")
        
        # Borrar en orden inverso de las dependencias de foreign keys
        tables = [
            'economic_indicators',
            'projects',
            'employees',
            'departments'
        ]
        
        for table in tables:
            try:
                cursor.execute(f"DELETE FROM {table}")
                logger.info(f"✓ Tabla '{table}' limpiada.")
            except Error as e:
                logger.error(f"Error al limpiar '{table}': {e}")
        
        # Resetear auto_increment
        for table in tables:
            try:
                cursor.execute(f"ALTER TABLE {table} AUTO_INCREMENT = 1")
                logger.info(f"✓ Auto_increment de '{table}' reiniciado.")
            except Error as e:
                logger.warning(f"No se pudo resetear auto_increment en '{table}': {e}")
        
        conn.commit()
        cursor.close()
        conn.close()
        logger.info("✓ Base de datos limpiada correctamente.")
        return True
        
    except Error as e:
        logger.error(f"Error al limpiar la base de datos: {e}")
        return False


if __name__ == "__main__":
    if "--yes" not in sys.argv:
        try:
            respuesta = input(f"Esto BORRARA todos los datos de '{DB_CONFIG.get('database')}'. ¿Continuar? [s/N] ")
        except EOFError:
            respuesta = ""
        if respuesta.strip().lower() not in ("s", "si", "sí", "y", "yes"):
            print("Cancelado. Nada fue borrado. (Usa --yes para omitir la confirmacion.)")
            sys.exit(0)
    clean_database()
