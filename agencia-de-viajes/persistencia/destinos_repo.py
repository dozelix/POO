import logging

import mysql.connector

from modelos.destino import Destino
from persistencia.base import BaseRepository

logger = logging.getLogger(__name__)


class DestinosRepository(BaseRepository):
    def obtener_todos(self):
        """Obtiene todos los destinos de la base de datos."""
        with self._db() as (conn, cursor):
            if conn is None:
                return []
            try:
                cursor.execute(
                    "SELECT id, nombre, descripcion, actividades, costo FROM destinos"
                )
                return [Destino(*row) for row in cursor.fetchall()]
            except mysql.connector.Error as e:
                logger.error("Error al obtener destinos: %s", e)
                return []

    def buscar_por_nombre(self, query):
        """Busca destinos cuyo nombre coincida parcialmente con la query."""
        with self._db() as (conn, cursor):
            if conn is None:
                return []
            try:
                cursor.execute(
                    "SELECT id, nombre, descripcion, actividades, costo "
                    "FROM destinos WHERE nombre LIKE %s",
                    (f"%{query}%",),
                )
                return [Destino(*row) for row in cursor.fetchall()]
            except mysql.connector.Error as e:
                logger.error("Error al buscar destinos: %s", e)
                return []
