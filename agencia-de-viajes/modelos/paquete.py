from dataclasses import dataclass


@dataclass
class Paquete:
    id: int
    nombre: str
    fecha_inicio: str
    fecha_fin: str
    cupos: int
    costo: int
    descripcion: str = ""
