"""Registro de tiempo de un empleado en un proyecto."""

from dataclasses import dataclass


@dataclass
class TimeRecord:
    date: str
    hours: float
    description: str
    employee_id: int
    project_id: int
