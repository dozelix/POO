"""Logica de negocio de registros de tiempo."""

from domain.time_record import TimeRecord
from utilities.validation import (
    validate_date,
    validate_description,
    validate_hours,
    validate_id,
)


class TimeRecordService:
    def __init__(self, repository):
        self.repository = repository

    def add_time_record(self, date, hours, description, employee_id, project_id):
        validate_date(date)
        hours = validate_hours(hours)
        validate_description(description)
        employee_id = validate_id(employee_id, "empleado_id")
        project_id = validate_id(project_id, "proyecto_id")
        record = TimeRecord(date, hours, description, employee_id, project_id)
        return self.repository.add(record)

    def list_time_records(self):
        return self.repository.list_all()

    def delete_time_record(self, record_id):
        return self.repository.delete(record_id)
