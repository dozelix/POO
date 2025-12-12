
from datos.repositorio import repositorio
from dominio.empleado import empleado
from utilidades.validaciones import (
    validar_nombre, validar_correo, validar_direccion, validar_telefono,
    validar_fecha, validar_salario, validar_id
)

class empleados_service:
    """
    Servicio de lógica de negocio para empleados.
    Aplica SRP: la lógica de negocio está aquí, la persistencia en el repositorio.
    """

    def __init__(self):
        self.repositorio = repositorio()

    def listar_empleados(self):
        return self.repositorio.db_obtener_empleados()

    def agregar_empleado(self, nombre, correo, edad, direccion, telefono, fecha_inicio, salario_str, departamento_str):
        # Validaciones de texto
        validar_nombre(nombre)
        validar_correo(correo)
        validar_direccion(direccion)
        validar_telefono(telefono)
        validar_fecha(fecha_inicio)
        
        # Conversión y validación de números
        salario_float = validar_salario(salario_str)
        departamento_id = validar_id(departamento_str, "departamento_id")
        
        # Crear entidad de dominio
        emp_obj = empleado(nombre, correo, edad, direccion, telefono, fecha_inicio, salario_float, departamento_id)
        
        # Delegar persistencia al repositorio
        return self.repositorio.db_agregar_empleado(nombre, direccion, telefono, correo, fecha_inicio, salario_float, departamento_id)

    def buscar_empleado_por_id(self, empleado_id):
        return self.repositorio.db_obtener_empleado_por_id(empleado_id)

    def actualizar_empleado(self, id, nombre, correo, edad, direccion, telefono, fecha_inicio, salario, departamento_id):
        validar_nombre(nombre)
        validar_correo(correo)
        validar_direccion(direccion)
        validar_telefono(telefono)
        validar_fecha(fecha_inicio)
        validar_salario(salario)
        departamento_id = validar_id(departamento_id, "departamento_id")
        emp_obj = empleado(nombre, correo, edad, direccion, telefono, fecha_inicio, salario, departamento_id)
        return self.repositorio.db_actualizar_empleado(id, nombre, direccion,telefono, correo, fecha_inicio, salario, departamento_id)

    def eliminar_empleado(self, empleado_id):
        return self.repositorio.db_eliminar_empleado(empleado_id)