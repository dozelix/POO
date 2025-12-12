
from datos.repositorio import repositorio
from dominio.proyecto import proyecto
from utilidades.validaciones import validar_nombre, validar_descripcion, validar_fecha

class proyecto_service:
	"""
	Servicio de lógica de negocio para proyectos.
	Aplica SRP: lógica aquí, persistencia en el repositorio.
	"""
	def __init__(self):
		self.repositorio = repositorio()

	def agregar_proyecto(self, nombre, descripcion, fecha_inicio):
		validar_nombre(nombre)
		validar_descripcion(descripcion)
		validar_fecha(fecha_inicio)
		proj_obj = proyecto(nombre, descripcion, fecha_inicio)
		return self.repositorio.db_agregar_proyecto(nombre, descripcion, fecha_inicio)

	def listar_proyectos(self):
		return self.repositorio.db_obtener_proyectos()

	def eliminar_proyecto(self, proyecto_id):
		return self.repositorio.db_eliminar_proyecto(proyecto_id)
