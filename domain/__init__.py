"""Entidades del dominio."""

from domain.administrator import Administrator
from domain.department import Department
from domain.employee import Employee
from domain.person import Person
from domain.project import Project
from domain.report import Report
from domain.time_record import TimeRecord

__all__ = [
    "Administrator",
    "Department",
    "Employee",
    "Person",
    "Project",
    "Report",
    "TimeRecord",
]
