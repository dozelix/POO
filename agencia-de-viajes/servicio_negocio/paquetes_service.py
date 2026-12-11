from modelos.reserva import Reserva
from persistencia.paquetes_repo import PaquetesRepository
from persistencia.reservas_repo import ReservasRepository


class PaquetesService:
    """Casos de uso de paquetes. La reserva de paquete se delega siempre
    en ReservasRepository (transaccion con bloqueo de cupos): este servicio
    ya no ejecuta SQL propio."""

    def __init__(self, repo=None, reservas_repo=None):
        self.repo = repo or PaquetesRepository()
        self.reservas_repo = reservas_repo or ReservasRepository()

    def obtener_todos_los_paquetes(self):
        return self.repo.obtener_todos()

    def procesar_reserva_paquete(self, usuario_id, paquete_id, cantidad_personas):
        if not paquete_id or not cantidad_personas:
            return False, "Datos incompletos."

        try:
            cantidad = int(cantidad_personas)
            if cantidad <= 0:
                return False, "La cantidad de personas debe ser positiva."
        except ValueError:
            return False, "Cantidad de personas inválida."

        paquete = self.repo.obtener_por_id(paquete_id)
        if not paquete:
            return False, "Paquete no encontrado."

        if paquete.cupos < cantidad:
            return False, "No hay suficientes cupos disponibles."

        # Se usa la fecha de inicio del paquete como fecha de reserva.
        reserva = Reserva(
            usuario_id=usuario_id,
            paquete_id=paquete_id,
            fecha_reserva=paquete.fecha_inicio,
            cantidad_personas=cantidad,
        )
        exito, mensaje = self.reservas_repo.crear_reserva_paquete(reserva)
        if exito:
            return True, f"Reserva del paquete '{paquete.nombre}' realizada con éxito."
        return exito, mensaje
