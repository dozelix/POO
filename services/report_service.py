"""Logica de negocio de informes."""

from domain.report import Report
from utilities.validation import (
    validate_date,
    validate_description,
    validate_id,
    validate_name,
)


class ReportService:
    def __init__(self, repository):
        self.repository = repository

    def add_report(self, type_, date, content, administrator_id):
        validate_name(type_, min_length=2)
        validate_date(date)
        validate_description(content)
        administrator_id = validate_id(administrator_id, "administrador_id")
        return self.repository.add(Report(type_, date, content, administrator_id))

    def list_reports(self):
        return self.repository.list_all()

    def delete_report(self, report_id):
        return self.repository.delete(report_id)
