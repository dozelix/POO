"""Base comun de los repositorios: una sola forma de abrir/cerrar conexion."""

from contextlib import contextmanager

from database import conexion_db


class BaseRepository:
    @contextmanager
    def _db(self, dictionary=False):
        """Yield (conn, cursor) via database.conexion_db().

        Si no hay conexion, yield (None, None): el llamador decide su
        retorno por defecto ([] / None / (False, mensaje)).
        """
        with conexion_db(dictionary=dictionary) as pair:
            yield pair
