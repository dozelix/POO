"""Tests de aceptación del refactor OOP de Agencia de Viajes (T-010).

Sin MySQL: modelos puros y servicios con repositorios fake. La única
excepción es el repo de reservas, que se prueba con una conexión falsa
parcheando database.crear_conexion.
"""

from modelos.destino import Destino
from modelos.paquete import Paquete
from modelos.reserva import Reserva
from modelos.usuario import Usuario
from persistencia.reservas_repo import ReservasRepository
from servicio_negocio.pais_service import PaisService
from servicio_negocio.paquetes_service import PaquetesService
from servicio_negocio.reserva_service import ReservaService


def test_modelos_dataclass():
    d = Destino(1, "Cancun", "Playa", "Kayak", 1000)
    assert (d.id, d.nombre, d.costo) == (1, "Cancun", 1000)

    p = Paquete(2, "Europa", "2026-05-10", "2026-05-20", 25, 4800000)
    assert p.descripcion == ""  # default del dataclass

    r = Reserva(usuario_id=3, fecha_reserva="2026-01-01", cantidad_personas=2, paquete_id=7)
    assert r.destino_id is None and r.id is None and r.fecha_creacion is None


def test_usuario_hash_y_verificacion():
    hashed = Usuario.hash_password("secreto123")
    assert hashed != "secreto123"
    assert Usuario.verify_password(hashed, "secreto123") is True
    assert Usuario.verify_password(hashed, "otra-clave") is False


def test_usuario_hash_pbkdf2_con_sal():
    import hashlib

    h1 = Usuario.hash_password("secreto123")
    h2 = Usuario.hash_password("secreto123")
    assert h1.startswith("pbkdf2_sha256$600000$")
    assert h1 != h2  # sal distinta por hash
    assert Usuario.verify_password(h1, "secreto123") is True
    assert Usuario.verify_password(h2, "secreto123") is True
    assert Usuario.es_hash_legado(h1) is False

    legado = hashlib.sha256("secreto123".encode("utf-8")).hexdigest()
    assert Usuario.es_hash_legado(legado) is True
    assert Usuario.verify_password(legado, "secreto123") is True
    assert Usuario.verify_password(legado, "otra-clave") is False
    assert Usuario.verify_password("hash-malformado$$", "x") is False


def test_login_con_hash_legado_lo_actualiza():
    import hashlib

    from servicio_negocio.usuario_service import UsuarioService

    class FakeRepo:
        def __init__(self, usuario):
            self.usuario = usuario
            self.hash_persistido = None

        def obtener_usuario_por_username(self, username):
            return self.usuario

        def actualizar_password_hash(self, usuario_id, nuevo_hash):
            self.hash_persistido = nuevo_hash
            return True

    legado = hashlib.sha256("secreto123".encode("utf-8")).hexdigest()
    usuario = Usuario(username="ana@algo.cl", password=legado, id=9)
    repo = FakeRepo(usuario)

    encontrado, _mensaje = UsuarioService(repo).autenticar_usuario("ana@algo.cl", "secreto123")

    assert encontrado is usuario
    assert repo.hash_persistido is not None
    assert repo.hash_persistido.startswith("pbkdf2_sha256$")
    assert usuario.password == repo.hash_persistido


class FakeReservasRepo:
    def __init__(self):
        self.recibida = None

    def crear_reserva_destino(self, reserva):
        self.recibida = reserva
        return True, "Reserva de destino creada exitosamente."


def test_reserva_service_destino_valida_y_delega():
    fake = FakeReservasRepo()
    service = ReservaService(fake)

    ok, _ = service.procesar_reserva_destino(1, 5, "2026-02-01", "3")
    assert ok is True
    assert fake.recibida.destino_id == 5 and fake.recibida.cantidad_personas == 3

    fake.recibida = None
    ok, mensaje = service.procesar_reserva_destino(1, 5, "2026-02-01", "0")
    assert ok is False and fake.recibida is None

    ok, _ = service.procesar_reserva_destino(1, 5, "2026-02-01", "abc")
    assert ok is False and fake.recibida is None


class FakePaquetesRepo:
    def __init__(self, cupos):
        self.cupos = cupos

    def obtener_por_id(self, paquete_id):
        return Paquete(paquete_id, "Maravillas", "2026-05-10", "2026-05-20", self.cupos, 100)


class FakeReservasPRepo:
    def __init__(self):
        self.recibida = None

    def crear_reserva_paquete(self, reserva):
        self.recibida = reserva
        return True, "Reserva creada exitosamente."


def test_paquetes_service_delega_en_reservas_repo():
    fake_reservas = FakeReservasPRepo()
    service = PaquetesService(repo=FakePaquetesRepo(cupos=10), reservas_repo=fake_reservas)

    ok, mensaje = service.procesar_reserva_paquete(1, 7, "2")
    assert ok is True and "Maravillas" in mensaje
    assert fake_reservas.recibida.paquete_id == 7
    assert fake_reservas.recibida.cantidad_personas == 2
    assert fake_reservas.recibida.fecha_reserva == "2026-05-10"


def test_paquetes_service_sin_cupos_no_delega():
    fake_reservas = FakeReservasPRepo()
    service = PaquetesService(repo=FakePaquetesRepo(cupos=1), reservas_repo=fake_reservas)

    ok, mensaje = service.procesar_reserva_paquete(1, 7, "5")
    assert ok is False and "cupos" in mensaje
    assert fake_reservas.recibida is None


def test_pais_service_mapeo():
    assert PaisService.nombre_para_busqueda("EE.UU.") == "USA"
    assert PaisService.nombre_para_busqueda("Reino Unido") == "United Kingdom"
    assert PaisService.nombre_para_busqueda("Chile") == "Chile"


class FakeCursor:
    def fetchone(self):
        return None  # paquete inexistente en la BD falsa

    def execute(self, *args):
        pass

    def close(self):
        pass


class FakeConn:
    def __init__(self):
        self.rollback_called = False

    def cursor(self, dictionary=False):
        return FakeCursor()

    def start_transaction(self):
        pass

    def commit(self):
        pass

    def rollback(self):
        self.rollback_called = True

    def close(self):
        pass


class FakeAdminRepo:
    def __init__(self):
        self.actualizacion = None

    def actualizar_cantidad_personas(self, reserva_id, cantidad):
        self.actualizacion = (reserva_id, cantidad)
        return True


def test_reserva_service_admin_valida_cantidad():
    fake = FakeAdminRepo()
    service = ReservaService(fake)

    for invalida in ("abc", "0", "-2", ""):
        ok, _mensaje = service.actualizar_cantidad_reserva(5, invalida)
        assert ok is False and fake.actualizacion is None

    ok, mensaje = service.actualizar_cantidad_reserva(5, "3")
    assert ok is True and mensaje == "Reserva actualizada."
    assert fake.actualizacion == (5, 3)


def test_reservas_repo_paquete_inexistente_no_explota(monkeypatch):
    fake_conn = FakeConn()
    monkeypatch.setattr("database.crear_conexion", lambda: fake_conn)

    reserva = Reserva(usuario_id=1, fecha_reserva="2026-01-01", cantidad_personas=2, paquete_id=999)
    ok, mensaje = ReservasRepository().crear_reserva_paquete(reserva)

    assert (ok, mensaje) == (False, "Paquete no encontrado.")
    assert fake_conn.rollback_called is True
