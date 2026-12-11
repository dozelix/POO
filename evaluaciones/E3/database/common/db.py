"""
Módulo de Acceso a Datos (DAO) de la aplicación.
Implementa BaseDAO con métodos estáticos para la ejecución de consultas.
Utiliza la configuración de la base de datos (DB_CONFIG).
"""
import mysql.connector
from mysql.connector import Error
import logging
from config import DB_CONFIG # Asumimos que DB_CONFIG se importa de config.py
from config import LOGGING_CONFIG
import logging.config
from typing import Optional, Tuple, List, Dict, Any

# Configuración del logging
logging.config.dictConfig(LOGGING_CONFIG)
logger = logging.getLogger(__name__)

class BaseDAO:
    """Clase estática para manejar la conexión y la ejecución de consultas SQL."""

    @staticmethod
    def _connect() -> Optional[mysql.connector.connection.MySQLConnection]:
        """Intenta establecer una nueva conexión a MySQL."""
        try:
            # Los parámetros de conexión vienen de DB_CONFIG
            # Si la contraseña está vacía, no la incluyas en el dict (para socket auth en Linux)
            config = dict(DB_CONFIG)
            if not config.get('password'):
                config.pop('password', None)
            
            connection = mysql.connector.connect(**config)
            if connection.is_connected():
                logger.debug("Conexión a MySQL establecida.")
                return connection
        except Error as e:
            logger.error(f"Error al conectar a MySQL: {e}")
            return None
        return None

    @staticmethod
    def execute_query(query: str, params: Optional[Tuple] = None) -> Optional[List[Tuple]]:
        """Ejecuta una consulta SQL SELECT y devuelve las tuplas de resultados."""
        conn = BaseDAO._connect()
        if not conn:
            return None
        
        results = None
        try:
            # Usamos cursor estándar (devuelve tuplas)
            cursor = conn.cursor() 
            cursor.execute(query, params)
            results = cursor.fetchall()

        except Error as e:
            logger.error(f"Error en execute_query: {e}")
            results = None
            
        finally:
            if 'cursor' in locals() and cursor:
                cursor.close()
            if conn.is_connected():
                conn.close()
                
        return results

    @staticmethod
    def execute_update(query: str, params: Optional[Tuple] = None) -> bool:
        """Ejecuta una consulta SQL de actualización (INSERT, UPDATE, DELETE)."""
        conn = BaseDAO._connect()
        if not conn:
            return False
        
        success = False
        try:
            cursor = conn.cursor()
            cursor.execute(query, params)
            conn.commit()
            success = True # La operación se realizó sin errores
            
        except Error as e:
            logger.error(f"Error en execute_update: {e}")
            conn.rollback()
            success = False
            
        finally:
            if 'cursor' in locals() and cursor:
                cursor.close()
            if conn.is_connected():
                conn.close()
                
        return success