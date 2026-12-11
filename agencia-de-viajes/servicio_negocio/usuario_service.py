# servicio_negocio/usuario_service.py
import logging
import re # Para las validaciones de negocio (ej. email)

from persistencia.usuarios_repo import UsuarioRepository
from modelos.usuario import Usuario

logger = logging.getLogger(__name__)

class UsuarioService:
    def __init__(self, repo: UsuarioRepository):
        # 🔑 Inyección de Dependencias
        self.repo = repo
    
    # --- Lógica de Negocio (Login) ---
    def autenticar_usuario(self, username, password_plana):
        """
        Busca el usuario y verifica la contraseña. 
        Retorna el objeto Usuario si es exitoso, None en caso contrario.
        """
        usuario_db = self.repo.obtener_usuario_por_username(username)
        
        if not usuario_db:
            return None, "Usuario no encontrado."
            
        # El servicio usa el Modelo para verificar la lógica intrínseca (hashing)
        if Usuario.verify_password(usuario_db.password, password_plana):
            # Upgrade transparente: un hash legado (SHA-256 sin sal) se
            # rehashea a PBKDF2 en el primer login. Best-effort: si falla
            # la persistencia, el login igual entra y se reintenta despues.
            if Usuario.es_hash_legado(usuario_db.password):
                nuevo_hash = Usuario.hash_password(password_plana)
                if self.repo.actualizar_password_hash(usuario_db.id, nuevo_hash):
                    usuario_db.password = nuevo_hash
                else:
                    logger.warning(
                        "No se pudo actualizar el hash legado del usuario %s", usuario_db.id
                    )
            return usuario_db, "Autenticación exitosa."
        else:
            return None, "Contraseña incorrecta."

    def obtener_rol(self, usuario_id):
        """Rol del usuario autenticado ('admin' / 'cliente')."""
        return self.repo.obtener_rol_por_id(usuario_id)

    # --- Lógica de Negocio (Registro) ---
    def registrar_usuario_nuevo(self, username, password_plana, nombre, apellido, correo):
        """
        Aplica validaciones, hashea la contraseña y delega el guardado al Repositorio.
        """
        # 1. Validaciones de Negocio
        if not re.match(r"[^@]+@[^@]+\.[^@]+", correo):
            return False, "Formato de correo inválido."
        if len(password_plana) < 8:
            return False, "La contraseña debe tener al menos 8 caracteres."
        
        # 2. Creación del Modelo con Contraseña Hasheada
        hashed_password = Usuario.hash_password(password_plana)
        
        nuevo_usuario = Usuario(
            username=username,
            password=hashed_password, # El modelo ya lleva el hash
            nombre=nombre,
            apellido=apellido,
            correo=correo
        )
        
        # 3. Delegar la Persistencia al Repositorio
        return self.repo.registrar_nuevo_usuario(nuevo_usuario)
