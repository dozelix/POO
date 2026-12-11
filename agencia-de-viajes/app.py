import os

from database import crear_conexion, inicializar_db_completa
from persistencia.usuarios_repo import UsuarioRepository
from servicio_negocio.usuario_service import UsuarioService
from ui.tkinter_app import App

ADMIN_CORREO = "admin@agencia.com"


def asegurar_admin():
    """Crea el usuario administrador por defecto si no existe.

    La clave sale de la variable de entorno AGENCIA_ADMIN_PASSWORD; sin
    ella se usa la clave demo historica y se avisa por consola (es una
    app de demostracion local: cambiala al desplegar).
    """
    conn = crear_conexion()
    if not conn:
        return

    cursor = conn.cursor()
    try:
        cursor.execute("SELECT id FROM usuarios WHERE correo = %s", (ADMIN_CORREO,))
        if cursor.fetchone():
            return

        clave = os.environ.get("AGENCIA_ADMIN_PASSWORD", "admin123")
        service = UsuarioService(UsuarioRepository())
        exito, mensaje = service.registrar_usuario_nuevo(
            ADMIN_CORREO, clave, "Admin", "Sistema", ADMIN_CORREO
        )
        if not exito:
            print(f"No se pudo crear el admin por defecto: {mensaje}")
            return

        # El registro crea un cliente; aqui se promueve a admin.
        cursor.execute(
            "UPDATE usuarios SET rol = 'admin' WHERE correo = %s", (ADMIN_CORREO,)
        )
        conn.commit()
        print(f"Admin creado: {ADMIN_CORREO}")
        if "AGENCIA_ADMIN_PASSWORD" not in os.environ:
            print("ADVERTENCIA: clave por defecto de demo; define AGENCIA_ADMIN_PASSWORD para cambiarla.")
    finally:
        cursor.close()
        conn.close()


def main():
    """
    Punto de entrada principal de la aplicación.
    1. Verifica e inicializa la base de datos MySQL.
    2. Lanza la interfaz gráfica Tkinter.
    """
    print("--- Iniciando Sistema de Agencia de Viajes ---")

    # 1. Inicialización de Base de Datos
    print("Verificando e inicializando base de datos...")
    if inicializar_db_completa():
        print("Base de datos lista.")
    else:
        print("ADVERTENCIA: Hubo problemas al inicializar la base de datos. La aplicación podría no funcionar correctamente.")

    # 1.5 Asegurar Admin
    asegurar_admin()

    # 2. Iniciar Interfaz Gráfica
    print("Lanzando interfaz gráfica...")
    app = App()
    app.mainloop()


if __name__ == "__main__":
    main()
