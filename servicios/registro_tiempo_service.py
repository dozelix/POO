
from datos.repositorio import repositorio
from dominio.registro_de_tiempo import registro_tiempo
from utilidades.validaciones import validar_fecha, validar_horas, validar_descripcion, validar_id

class registro_tiempo_service:
	"""
	Servicio de lógica de negocio para registros de tiempo.
	Aplica SRP: lógica aquí, persistencia en el repositorio.
	"""
	def __init__(self):
		self.repositorio = repositorio()

	def agregar_registro(self, fecha, horas, descripcion, empleado_id, proyecto_id):
		validar_fecha(fecha)
		horas = validar_horas(horas)
		validar_descripcion(descripcion)
		empleado_id = validar_id(empleado_id, "empleado_id")
		proyecto_id = validar_id(proyecto_id, "proyecto_id")
		registro_obj = registro_tiempo(fecha, horas, descripcion, empleado_id, proyecto_id)
		return self.repositorio.db_agregar_registro_tiempo(fecha, horas, descripcion, empleado_id, proyecto_id)

	def listar_registros(self):
		return self.repositorio.db_obtener_registros_tiempo()

	def eliminar_registro(self, registro_id):
		return self.repositorio.db_eliminar_registro_tiempo(registro_id)
