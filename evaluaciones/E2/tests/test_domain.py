import pytest

from domain.administrator import Administrator
from domain.employee import Employee
from domain.person import Person


def make_employee(**overrides):
    data = dict(
        name="Ana",
        email="ana@algo.cl",
        age=30,
        address="Calle Siempre 123",
        phone="+56912345678",
        start_date="2020-01-01",
        salary=1_000_000,
        department_id=1,
    )
    data.update(overrides)
    return Employee(**data)


def test_person_cannot_be_instantiated_directly():
    # Person es abstracta: define calculate_bonus.
    with pytest.raises(TypeError):
        Person("Ana", "ana@algo.cl", 30)


def test_under_18_rejected():
    with pytest.raises(ValueError, match="menor de edad"):
        make_employee(age=17)


def test_employee_bonus_is_10_percent():
    assert make_employee().calculate_bonus() == 100_000.0


def test_administrator_bonus_is_fixed():
    admin = Administrator("Admin", "adm@algo.cl", 40)
    assert admin.calculate_bonus() == 500_000.0


def test_bonus_polymorphism():
    people = [make_employee(), Administrator("Admin", "adm@algo.cl", 40)]
    assert [p.calculate_bonus() for p in people] == [100_000.0, 500_000.0]


@pytest.mark.parametrize("bad_salary", [None, "abc", "1000x"])
def test_invalid_salary_raises_value_error(bad_salary):
    # Antes "abc" lanzaba TypeError; ahora siempre ValueError (T-003).
    with pytest.raises(ValueError):
        make_employee(salary=bad_salary)


@pytest.mark.parametrize("bad_salary", [0, -1])
def test_non_positive_salary_rejected_in_domain(bad_salary):
    # Antes el dominio aceptaba 0; unificado con el servicio (T-003).
    with pytest.raises(ValueError, match="positivo"):
        make_employee(salary=bad_salary)


def test_salary_string_is_converted():
    assert make_employee(salary="1500000").salary == 1_500_000.0


def test_show_info_includes_employee_fields():
    info = make_employee().show_info()
    assert "Ana" in info
    assert "Dirección" in info
    assert "1000000" in info
