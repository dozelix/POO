import logging

import mysql.connector

from modelos.usuario import Usuario
from persistencia.base import BaseRepository

logger = logging.getLogger(__name__)


class UsuarioRepository(BaseRepository):
    """Maneja las operaciones CRUD de la tabla 'usuarios' de MySQL."""

    def obtener_usuario_por_username(self, username):
        """Busca y retorna un objeto Usuario por nombre de usuario."""
        with self._db(dictionary=True) as (conn, cursor):
            if conn is None:
                return None
            try:
                cursor.execute(
                    "SELECT id, username, password_hash, nombre, apellido, correo "
                    "FROM usuarios WHERE username = %s",
                    (username,),
                )
                data = cursor.fetchone()
                if data:
                    return Usuario(
                        id=data["id"],
                        username=data["username"],
                        password=data["password_hash"],  # Esto es el hash
                        nombre=data["nombre"],
                        apellido=data["apellido"],
                        correo=data["correo"],
                    )
                return None
            except mysql.connector.Error as e:
                logger.error("Error al obtener usuario: %s", e)
                return None

    def obtener_rol_por_id(self, usuario_id):
        """Rol del usuario (para el login); 'cliente' por defecto."""
        with self._db() as (conn, cursor):
            if conn is None:
                return "cliente"
            try:
                cursor.execute(
                    "SELECT rol FROM usuarios WHERE id = %s", (usuario_id,)
                )
                res = cursor.fetchone()
                return res[0] if res else "cliente"
            except mysql.connector.Error as e:
                logger.error("Error al obtener el rol de %s: %s", usuario_id, e)
                return "cliente"

    def actualizar_password_hash(self, usuario_id, nuevo_hash):
        """Actualiza el hash de un usuario (upgrade PBKDF2 desde el legado)."""
        with self._db() as (conn, cursor):
            if conn is None:
                return False
            try:
                cursor.execute(
                    "UPDATE usuarios SET password_hash = %s WHERE id = %s",
                    (nuevo_hash, usuario_id),
                )
                return cursor.rowcount > 0
            except mysql.connector.Error as e:
                logger.error("Error al actualizar el hash de %s: %s", usuario_id, e)
                return False

    def registrar_nuevo_usuario(self, usuario: Usuario):
        """Inserta un nuevo usuario en la base de datos."""
        with self._db() as (conn, cursor):
            if conn is None:
                return False, "Error de conexión a la base de datos."
            try:
                # 1. Verificar unicidad con la misma conexion abierta
                cursor.execute(
                    "SELECT id FROM usuarios WHERE username = %s",
                    (usuario.username,),
                )
                if cursor.fetchone():
                    return False, "El nombre de usuario ya está registrado."

                # 2. Insertar el nuevo usuario (el hash viene del servicio)
                cursor.execute(
                    """
                    INSERT INTO usuarios (username, password_hash, nombre, apellido, correo)
                    VALUES (%s, %s, %s, %s, %s)
                    """,
                    (usuario.username, usuario.password, usuario.nombre,
                     usuario.apellido, usuario.correo),
                )
                return True, "Registro exitoso."
            except mysql.connector.Error as e:
                logger.error("Error al registrar usuario: %s", e)
                return False, f"Error de BD al registrar: {e}"
