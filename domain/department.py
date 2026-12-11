"""Departamento."""

from dataclasses import dataclass


@dataclass
class Department:
    name: str
    manager_id: int
