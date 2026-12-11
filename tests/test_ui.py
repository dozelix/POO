"""Seam de UI sin pantalla (T-006/T-008): se ejercita _submit/_save creando
la vista sin __init__ (sin Tk) y capturando el feedback inline. El smoke
real con ventana se hizo manualmente sobre display (T-007/T-008)."""

import pytest

from ui.base_form import BaseForm
from ui.employee_view import EmployeeForm
from ui.theme import COLORS


class FakeVar:
    def __init__(self, value=""):
        self._value = value

    def get(self):
        return self._value

    def set(self, value):
        self._value = value


class FakeLabel:
    def __init__(self):
        self.config = {}

    def configure(self, **kwargs):
        self.config.update(kwargs)


def make_form(callback, values):
    form = BaseForm.__new__(BaseForm)  # sin Tk: solo el seam _submit/_show_feedback
    form.vars = {key: FakeVar(value) for key, value in values.items()}
    form.submit_callback = callback
    form.feedback = FakeLabel()
    return form


def test_submit_success_feedback_once_and_clears():
    form = make_form(lambda data: 7, {"name": "Ana"})
    form._submit()
    assert form.feedback.config["text"] == "Registro guardado correctamente (ID: 7)"
    assert form.feedback.config["bg"] == COLORS["success_bg"]
    assert form.vars["name"].get() == ""


def test_submit_success_without_id_generic_feedback():
    form = make_form(lambda data: None, {"name": "Ana"})
    form._submit()
    assert form.feedback.config["text"] == "Registro guardado correctamente"
    assert form.feedback.config["bg"] == COLORS["success_bg"]
    assert form.vars["name"].get() == ""


def test_submit_error_feedback_and_keeps_data():
    def fail(data):
        raise ValueError("No puede ser menor de edad.")

    form = make_form(fail, {"name": "Ana"})
    form._submit()
    assert "menor de edad" in form.feedback.config["text"]
    assert form.feedback.config["bg"] == COLORS["error_bg"]
    assert form.feedback.config["fg"] == COLORS["error_fg"]
    assert form.vars["name"].get() == "Ana"


class FakeEmployeeService:
    def __init__(self):
        self.received = None

    def add_employee(self, *args):
        self.received = args
        return 5


def test_employee_form_save_delegates_all_fields_in_order():
    form = EmployeeForm.__new__(EmployeeForm)  # sin Tk: solo el seam _save
    form.employee_service = FakeEmployeeService()
    data = {
        "name": "Ana", "email": "ana@algo.cl", "age": "30",
        "address": "Calle Siempre 123", "phone": "+56912345678",
        "start_date": "2020-01-01", "salary": "1000000", "department_id": "1",
    }
    assert form._save(data) == 5
    assert form.employee_service.received == (
        "Ana", "ana@algo.cl", "30", "Calle Siempre 123", "+56912345678",
        "2020-01-01", "1000000", "1",
    )


def test_base_form_defaults():
    # Defaults documentados: 2 columnas y boton generico si nadie los pasa.
    import inspect

    sig = inspect.signature(BaseForm.__init__)
    assert sig.parameters["columns"].default == 2
    assert sig.parameters["submit_text"].default == "Guardar registro"
    with pytest.raises(TypeError):
        sig.bind(object(), [], "t", lambda d: None, unknown_option=True)
