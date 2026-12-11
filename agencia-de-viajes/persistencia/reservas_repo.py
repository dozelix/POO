import logging

import mysql.connector

from modelos.reserva import Reserva
from persistencia.base import BaseRepository

logger = logging.getLogger(__name__)


class ReservasRepository(BaseRepository):
    """Interactua con la tabla 'reservas' de MySQL."""

    def crear_reserva_paquete(self, reserva: Reserva):
        """Transaccion: verifica cupos, los descuenta y guarda la reserva."""
        with self._db() as (conn, cursor):
            if conn is None:
                return False, "Error de conexión a la base de datos."
            try:
                conn.start_transaction()

                cursor.execute(
                    "SELECT cupos FROM paquetes WHERE id = %s FOR UPDATE",
                    (reserva.paquete_id,),
                )
                fila = cursor.fetchone()
                if fila is None:
                    conn.rollback()
                    return False, "Paquete no encontrado."
                cupos_actuales = fila[0]

                if cupos_actuales < reserva.cantidad_personas:
                    conn.rollback()
                    return False, "No hay suficientes cupos disponibles."

                cursor.execute(
                    "UPDATE paquetes SET cupos = cupos - %s WHERE id = %s",
                    (reserva.cantidad_personas, reserva.paquete_id),
                )
                cursor.execute(
                    """
                    INSERT INTO reservas
                    (usuario_id, destino_id, paquete_id, fecha_reserva, cantidad_personas)
                    VALUES (%s, %s, %s, %s, %s)
                    """,
                    (reserva.usuario_id, reserva.destino_id, reserva.paquete_id,
                     reserva.fecha_reserva, reserva.cantidad_personas),
                )
                conn.commit()
                return True, "Reserva creada exitosamente."
            except mysql.connector.Error as e:
                logger.error("Error en la transaccion de reserva: %s", e)
                conn.rollback()
                return False, "Error al procesar la transacción de la reserva."

    def crear_reserva_destino(self, reserva: Reserva):
        """Guarda una reserva de un destino individual."""
        with self._db() as (conn, cursor):
            if conn is None:
                return False, "Error de conexión."
            try:
                cursor.execute(
                    """
                    INSERT INTO reservas
                    (usuario_id, destino_id, fecha_reserva, cantidad_personas)
                    VALUES (%s, %s, %s, %s)
                    """,
                    (reserva.usuario_id, reserva.destino_id,
                     reserva.fecha_reserva, reserva.cantidad_personas),
                )
                return True, "Reserva de destino creada exitosamente."
            except Exception as e:
                logger.error("Error al crear reserva de destino: %s", e)
                return False, f"Error al guardar reserva: {e}"

    def obtener_reservas_por_usuario(self, usuario_id):
        """Obtiene el historial de reservas de un usuario con detalles."""
        with self._db(dictionary=True) as (conn, cursor):
            if conn is None:
                return []
            try:
                cursor.execute(
                    """
                    SELECT r.id,
                           COALESCE(d.nombre, p.nombre, 'Desconocido') as nombre_item,
                           r.fecha_reserva,
                           r.cantidad_personas,
                           COALESCE(d.costo * r.cantidad_personas, 0) as costo_total
                    FROM reservas r
                    LEFT JOIN destinos d ON r.destino_id = d.id
                    LEFT JOIN paquetes p ON r.paquete_id = p.id
                    WHERE r.usuario_id = %s
                    ORDER BY r.fecha_reserva DESC
                    """,
                    (usuario_id,),
                )
                return cursor.fetchall()
            except mysql.connector.Error as e:
                logger.error("Error al obtener historial: %s", e)
                return []
