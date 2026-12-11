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

    def obtener_historial(self, usuario_id):
        """Devuelve la lista de reservas de un usuario."""
        return self.repo.obtener_reservas_por_usuario(usuario_id)
