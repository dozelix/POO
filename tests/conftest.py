import pytest

from data.administrator_repository import AdministratorRepository
from data.database import Database
from data.department_repository import DepartmentRepository
from data.employee_repository import EmployeeRepository
from data.project_repository import ProjectRepository
from data.report_repository import ReportRepository
from data.time_record_repository import TimeRecordRepository
from services.administrator_service import AdministratorService
from services.department_service import DepartmentService
from services.employee_service import EmployeeService
from services.project_service import ProjectService
from services.report_service import ReportService
from services.time_record_service import TimeRecordService


@pytest.fixture
def database(tmp_path):
    return Database(tmp_path / "test.db")


@pytest.fixture
def employee_service(database):
    return EmployeeService(EmployeeRepository(database))


@pytest.fixture
def department_service(database):
    return DepartmentService(DepartmentRepository(database))


@pytest.fixture
def project_service(database):
    return ProjectService(ProjectRepository(database))


@pytest.fixture
def report_service(database):
    return ReportService(ReportRepository(database))


@pytest.fixture
def time_record_service(database):
    return TimeRecordService(TimeRecordRepository(database))


@pytest.fixture
def administrator_service(database):
    return AdministratorService(AdministratorRepository(database))


VALID_EMPLOYEE = dict(
    name="Ana María",
    email="ana@algo.cl",
    age="30",
    address="Calle Siempre 123",
    phone="+56 9 1234 5678",
    start_date="2020-01-01",
    salary="1000000",
    department_id="1",
)
