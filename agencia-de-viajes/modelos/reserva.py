from dataclasses import dataclass
from typing import Optional


@dataclass
class Reserva:
    usuario_id: int
    fecha_reserva: str
    cantidad_personas: int
    paquete_id: Optional[int] = None
    destino_id: Optional[int] = None
    id: Optional[int] = None
    # Se asigna automaticamente en la base de datos al insertar.
    fecha_creacion: Optional[str] = None
