import logging

from mysql.connector import Error

from modelos.paquete import Paquete
from persistencia.base import BaseRepository

logger = logging.getLogger(__name__)


def _desde_fila(row):
    return Paquete(
        row["id"], row["nombre"], row["fecha_inicio"], row["fecha_fin"],
        row["cupos"], row["costo"], row["descripcion"],
    )


class PaquetesRepository(BaseRepository):
    def obtener_todos(self):
        with self._db(dictionary=True) as (conn, cursor):
            if conn is None:
                return []
            try:
                cursor.execute("SELECT * FROM paquetes")
                return [_desde_fila(row) for row in cursor.fetchall()]
            except Error as e:
                logger.error("Error al obtener paquetes: %s", e)
                return []

    def obtener_por_id(self, id):
        with self._db(dictionary=True) as (conn, cursor):
            if conn is None:
                return None
            try:
                cursor.execute("SELECT * FROM paquetes WHERE id = %s", (id,))
                row = cursor.fetchone()
                return _desde_fila(row) if row else None
            except Error as e:
                logger.error("Error al obtener paquete: %s", e)
                return None
