"""
Módulo de configuración de la aplicación.
Centraliza todas las configuraciones del sistema, cargadas desde .env.
"""
import os
import logging
from pathlib import Path
from dotenv import load_dotenv

# --- Configuración Inicial ---

# Determinar el directorio base del proyecto
BASE_DIR = Path(__file__).resolve().parent

# Cargar variables de entorno del archivo .env
# NOTA: Debes crear un archivo .env en la raíz del proyecto
load_dotenv(BASE_DIR / '.env')

def get_env(key, default=None, type_func=str):
    """Obtiene una variable de entorno, aplica una función de tipo y maneja el valor por defecto."""
    value = os.getenv(key)
    if value is None or value == '':
        return default
    try:
        # Intenta convertir el valor (ej. a int)
        return type_func(value)
    except ValueError:
        # Usa el valor por defecto si la conversión falla
        logging.warning(f"Error al convertir la variable de entorno '{key}' a {type_func.__name__}. Usando valor por defecto.")
        return default


MYSQL_HOST = get_env('MYSQL_HOST', 'localhost')
MYSQL_DATABASE = get_env('MYSQL_DATABASE', 'app_gestion')
MYSQL_USER = get_env('MYSQL_USER', 'app_user')
MYSQL_PASSWORD = get_env('MYSQL_PASSWORD', '')  # Sin default: definela en tu .env
MYSQL_PORT = get_env('MYSQL_PORT', 3306, int)

# Configuración para usuario admin (root) - para inicialización de BD
MYSQL_ADMIN_USER = get_env('MYSQL_ADMIN_USER', 'root')
MYSQL_ADMIN_PASSWORD = get_env('MYSQL_ADMIN_PASSWORD', '')

DB_CONFIG = {
    'host': MYSQL_HOST,
    'database': MYSQL_DATABASE,
    'user': MYSQL_USER,
    'password': MYSQL_PASSWORD,
    'port': MYSQL_PORT,
}

# --- 2. CONFIGURACIÓN DE LOGGING ---
# Usamos un nivel de INFO para desarrollo/producción
LOG_LEVEL = get_env('LOG_LEVEL', 'INFO')  

LOGGING_CONFIG = {
    'version': 1,
    'disable_existing_loggers': False,
    'formatters': {
        'standard': {
            'format': '%(asctime)s [%(levelname)s] %(name)s: %(message)s'
        },
    },
    'handlers': {
        'console': {
            'class': 'logging.StreamHandler',
            'formatter': 'standard',
            'level': LOG_LEVEL,
        },
    },
    'root': {
        'handlers': ['console'],
        'level': LOG_LEVEL,
    },
    'loggers': {
        'backend': { # Para los módulos de lógica de negocio
            'level': LOG_LEVEL,
            'propagate': True
        },
        'mysql.connector': {
            'level': 'WARNING',  # Suprimir logs detallados del conector de MySQL
            'handlers': ['console'],
            'propagate': False
        }
    }
}

# --- 3. CONFIGURACIÓN DE APIs ---\
# API de Indicadores Económicos (Mindicador de Chile)
API_MINDICADOR_URL = get_env('API_MINDICADOR_URL', 'https://mindicador.cl/api')
API_MINDICADOR_TIMEOUT = get_env('API_MINDICADOR_TIMEOUT', 5, int)
API_MINDICADOR_KEY = get_env('API_MINDICADOR_KEY', '') # La API de Mindicador no requiere key

API_CONFIG = {
    'mindicador': {
        'base_url': API_MINDICADOR_URL,
        'timeout': API_MINDICADOR_TIMEOUT,
        'key': API_MINDICADOR_KEY
    },
}

# --- 4. CONFIGURACIÓN DE LA INTERFAZ GRÁFICA (UI) ---
UI_CONFIG = {
    'window_title': 'Gestión de Empleados e Indicadores',
    'window_size': '900x700',
}