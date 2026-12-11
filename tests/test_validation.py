import pytest

from utilities.validation import (
    validate_address,
    validate_age,
    validate_date,
    validate_description,
    validate_email,
    validate_hours,
    validate_id,
    validate_name,
    validate_phone,
    validate_salary,
)


def test_name_accepts_accents_and_spaces():
    validate_name("Ana María")


@pytest.mark.parametrize("bad", ["", "A", "Ana123", None, 42])
def test_name_rejects_invalid(bad):
    with pytest.raises(ValueError):
        validate_name(bad)


def test_email():
    validate_email("ana@algo.cl")
    with pytest.raises(ValueError):
        validate_email("ana@algo")


def test_address_length():
    validate_address("Calle Siempre 123")
    with pytest.raises(ValueError):
        validate_address("Cll")


def test_phone_formatted_and_integer_input():
    validate_phone("+56 9 1234 5678")
    validate_phone(9123456789)  # antes: TypeError de re.sub (bug T-001)
    with pytest.raises(ValueError):
        validate_phone("123")


def test_past_date_ok():
    validate_date("2020-01-01")


def test_future_date_says_future_not_format():
    # Regresion T-002/T-004: antes el mensaje era "formato YYYY-MM-DD".
    with pytest.raises(ValueError, match="futura"):
        validate_date("2999-01-01")


def test_invalid_date_format():
    with pytest.raises(ValueError, match="formato"):
        validate_date("01/01/2020")


def test_salary_converts_and_rejects_non_positive_with_clear_message():
    assert validate_salary("1000") == 1000.0
    with pytest.raises(ValueError, match="positivo"):
        validate_salary("0")
    with pytest.raises(ValueError):
        validate_salary("-5")
    with pytest.raises(ValueError):
        validate_salary("none")
    with pytest.raises(ValueError):
        validate_salary("")


def test_id_zero_says_greater_than_zero():
    # Regresion: antes el except tapaba el mensaje y decia generico.
    assert validate_id("3", "departamento_id") == 3
    with pytest.raises(ValueError, match="mayor a 0"):
        validate_id(0, "departamento_id")
    with pytest.raises(ValueError, match="válido"):
        validate_id("x", "departamento_id")


def test_hours_zero_says_positive():
    assert validate_hours("2.5") == 2.5
    with pytest.raises(ValueError, match="positivo"):
        validate_hours("0")


def test_age():
    assert validate_age("30") == 30
    with pytest.raises(ValueError, match="menor de edad"):
        validate_age("17")
    with pytest.raises(ValueError):
        validate_age("abc")


def test_description_min_length():
    validate_description("Descripcion suficientemente larga")
    with pytest.raises(ValueError):
        validate_description("abc")


def test_bool_is_not_a_number():
    # B4 (revision QA): True no debe colar como 1.0/1.
    with pytest.raises(ValueError):
        validate_salary(True)
    with pytest.raises(ValueError):
        validate_hours(True)
    with pytest.raises(ValueError):
        validate_id(True, "departamento_id")


def test_fractional_id_rejected_not_truncated():
    with pytest.raises(ValueError, match="válido"):
        validate_id(1.9, "departamento_id")
