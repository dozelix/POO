"""Formulario de empleado: reutiliza BaseForm (mismo camino que el resto)."""

from ui.base_form import BaseForm

FIELDS = [
    ("name", "Nombre completo"),
    ("email", "Correo electrónico"),
    ("age", "Edad"),
    ("address", "Dirección"),
    ("phone", "Teléfono"),
    ("start_date", "Fecha de inicio (YYYY-MM-DD)"),
    ("salary", "Salario mensual ($)"),
    ("department_id", "ID del departamento"),
]


class EmployeeForm(BaseForm):
    def __init__(self, master, employee_service):
        self.employee_service = employee_service
        super().__init__(
            master,
            FIELDS,
            "Empleado",
            self._save,
            subtitle="Datos personales y contrato del empleado",
            columns=2,
            submit_text="Guardar empleado",
        )

    def _save(self, data):
        # La vista solo pasa lo tipeado; el servicio valida y convierte.
        return self.employee_service.add_employee(
            data["name"],
            data["email"],
            data["age"],
            data["address"],
            data["phone"],
            data["start_date"],
            data["salary"],
            data["department_id"],
        )
