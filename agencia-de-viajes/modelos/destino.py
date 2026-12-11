from dataclasses import dataclass


@dataclass
class Destino:
    id: int
    nombre: str
    descripcion: str
    actividades: str
    costo: int
