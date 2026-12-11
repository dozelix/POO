from modelos.reserva import Reserva
from persistencia.reservas_repo import ReservasRepository


class ReservaService:
    def __init__(self, reservas_repository: ReservasRepository):
        # Inyeccion de dependencias: el servicio recibe su repositorio.
        self.repo = reservas_repository

    def procesar_reserva_destino(self, usuario_id, destino_id, fecha_str, cantidad_personas_str):
        """Procesa la reserva de un destino individual."""
        try:
            cantidad = int(cantidad_personas_str)
        except ValueError:
            return False, "Cantidad inválida."

        if cantidad <= 0:
            return False, "La cantidad debe ser mayor a 0."

        if not fecha_str:
            return False, "La fecha es obligatoria."

        reserva = Reserva(
            usuario_id=usuario_id,
            destino_id=destino_id,
            fecha_reserva=fecha_str,
            cantidad_personas=cantidad,
        )
        return self.repo.crear_reserva_destino(reserva)

    # --- Casos de uso del panel de administracion ---

    def listar_reservas_globales(self, filtro_correo=None):
        return self.repo.listar_reservas_globales(filtro_correo)

    def eliminar_reserva(self, reserva_id):
        return self.repo.eliminar_reserva(reserva_id)

    def actualizar_cantidad_reserva(self, reserva_id, cantidad_str):
        try:
            cantidad = int(cantidad_str)
        except (TypeError, ValueError):
            return False, "Ingresa un número válido."
        if cantidad < 1:
            return False, "Ingresa un número válido."
        if self.repo.actualizar_cantidad_personas(reserva_id, cantidad):
            return True, "Reserva actualizada."
        return False, "No se pudo actualizar la reserva."

    def obtener_historial(self, usuario_id):
        """Devuelve la lista de reservas de un usuario."""
        return self.repo.obtener_reservas_por_usuario(usuario_id)
