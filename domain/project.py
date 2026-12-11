"""Proyecto."""

from dataclasses import dataclass


@dataclass
class Project:
    name: str
    description: str
    start_date: str
