import pytest

from tests.conftest import VALID_EMPLOYEE


def test_employee_roundtrip(employee_service):
    emp_id = employee_service.add_employee(**VALID_EMPLOYEE)
    assert isinstance(emp_id, int) and emp_id >= 1

    listed = employee_service.list_employees()
    assert len(listed) == 1 and listed[0]["correo"] == "ana@algo.cl"
    assert listed[0]["salario"] == 1_000_000.0

    found = employee_service.get_employee_by_id(emp_id)
    assert found["nombre"] == "Ana María"

    # Regresion: el salario validado en update ahora SI se persiste.
    employee_service.update_employee(
        emp_id, **{**VALID_EMPLOYEE, "age": 31, "salary": "2000000", "department_id": "2"}
    )
    updated = employee_service.get_employee_by_id(emp_id)
    assert updated["salario"] == 2_000_000.0
    assert updated["departamento_id"] == 2

    assert employee_service.delete_employee(emp_id) == 1
    assert employee_service.list_employees() == []
    assert employee_service.get_employee_by_id(emp_id) is None


def test_invalid_employee_persists_nothing(employee_service):
    with pytest.raises(ValueError):
        employee_service.add_employee(**{**VALID_EMPLOYEE, "email": "malo"})
    assert employee_service.list_employees() == []


def test_under_18_employee_rejected(employee_service):
    with pytest.raises(ValueError, match="menor de edad"):
        employee_service.add_employee(**{**VALID_EMPLOYEE, "age": "17"})
    assert employee_service.list_employees() == []


def test_department_roundtrip(department_service):
    dept_id = department_service.add_department("Informatica", "3")
    assert dept_id >= 1
    assert department_service.list_departments()[0]["nombre"] == "Informatica"
    assert department_service.delete_department(dept_id) == 1
    assert department_service.list_departments() == []


def test_department_manager_id_zero_rejected(department_service):
    with pytest.raises(ValueError, match="mayor a 0"):
        department_service.add_department("Informatica", "0")


def test_project_roundtrip(project_service):
    pid = project_service.add_project("Migracion", "Migrar la plataforma", "2024-01-01")
    assert pid >= 1 and len(project_service.list_projects()) == 1
    assert project_service.delete_project(pid) == 1


def test_report_roundtrip(report_service):
    rid = report_service.add_report("Mensual", "2024-02-01", "Informe mensual de gestion", "1")
    assert rid >= 1 and len(report_service.list_reports()) == 1
    assert report_service.delete_report(rid) == 1


def test_time_record_roundtrip(time_record_service):
    rid = time_record_service.add_time_record("2024-02-02", "3.5", "Trabajo del dia", "1", "1")
    record = time_record_service.list_time_records()[0]
    assert rid >= 1 and record["horas"] == 3.5
    assert time_record_service.delete_time_record(rid) == 1


def test_administrator_roundtrip(administrator_service):
    aid = administrator_service.add_administrator("Admin Uno", "adm@algo.cl", "45")
    assert aid >= 1
    assert administrator_service.list_administrators()[0]["correo"] == "adm@algo.cl"
    assert administrator_service.delete_administrator(aid) == 1


def test_administrator_invalid_email_rejected(administrator_service):
    with pytest.raises(ValueError):
        administrator_service.add_administrator("Admin", "malo", "45")
    assert administrator_service.list_administrators() == []
