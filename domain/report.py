"""Informe emitido por un administrador."""

from dataclasses import dataclass


@dataclass
class Report:
    type: str
    date: str
    content: str
    administrator_id: int
