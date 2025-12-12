
from datos.repositorio import repositorio
from dominio.informe import informe
from utilidades.validaciones import validar_nombre, validar_fecha, validar_descripcion, validar_id

class informe_service:
	"""
	Servicio de lógica de negocio para informes.
	Aplica SRP: lógica aquí, persistencia en el repositorio.
	"""
	def __init__(self):
		self.repositorio = repositorio()

	def agregar_informe(self, tipo, fecha, contenido, administrador_id):
		validar_nombre(tipo, min_length=2)
		validar_fecha(fecha)
		validar_descripcion(contenido)
		administrador_id = validar_id(administrador_id, "administrador_id")
		informe_obj = informe(tipo, fecha, contenido, administrador_id)
		return self.repositorio.db_agregar_informe(tipo, fecha, contenido, administrador_id)

	def listar_informes(self):
		return self.repositorio.db_obtener_informes()

	def eliminar_informe(self, informe_id):
		return self.repositorio.db_eliminar_informe(informe_id)
