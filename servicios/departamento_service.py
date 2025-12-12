
from datos.repositorio import repositorio
from dominio.departamento import departamento
from utilidades.validaciones import validar_nombre, validar_id

class departamento_service:
	"""
	Servicio de lógica de negocio para departamentos.
	Aplica SRP: lógica aquí, persistencia en el repositorio.
	"""
	def __init__(self):
		self.repositorio = repositorio()

	def agregar_departamento(self, nombre, gerente_id):
		validar_nombre(nombre)
		gerente_id = validar_id(gerente_id, "gerente_id")
		departamento_obj = departamento(nombre, gerente_id)
		return self.repositorio.db_agregar_departamento(nombre, gerente_id)

	def listar_departamentos(self):
		return self.repositorio.db_obtener_departamentos()

	def eliminar_departamento(self, departamento_id):
		return self.repositorio.db_eliminar_departamento(departamento_id)
