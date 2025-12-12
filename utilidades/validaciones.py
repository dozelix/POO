import re
from datetime import datetime

def validar_nombre(nombre, min_length=2):
    if not nombre or len(nombre) < min_length:
        raise ValueError(f"El nombre es obligatorio y debe tener al menos {min_length} caracteres.")
    if not re.match(r'^[a-zA-ZáéíóúÁÉÍÓÚñÑ\s]+$', nombre):
        raise ValueError("El nombre solo puede contener letras y espacios.")

def validar_correo(correo):
    if not correo:
        raise ValueError("El correo es obligatorio.")
    if not re.match(r'^[\w\.-]+@[\w\.-]+\.\w+$', correo):
        raise ValueError("El correo debe tener un formato válido (ej: usuario@dominio.com).")

def validar_direccion(direccion):
    if not direccion or not (5 <= len(direccion) <= 100):
        raise ValueError("La dirección debe tener entre 5 y 100 caracteres.")

def validar_telefono(telefono):
    telefono_limpio = re.sub(r'[^\d]', '', telefono)
    if not (10 <= len(telefono_limpio) <= 15 and telefono_limpio.isdigit()):
        raise ValueError("El teléfono debe tener entre 10 y 15 dígitos numéricos.")

def validar_fecha(fecha):
    if not fecha:
        raise ValueError("La fecha es obligatoria.")
    try:
        fecha_dt = datetime.strptime(fecha, '%Y-%m-%d')
        if fecha_dt > datetime.now():
            raise ValueError("La fecha no puede ser futura.")
    except ValueError:
        raise ValueError("La fecha debe estar en formato YYYY-MM-DD y ser válida.")

def validar_salario(salario):
    if salario is None or salario == "none" or salario == "":
        raise ValueError("El salario no puede estar vacío o ser 'none'")
    try:
        salario_float = float(salario)
        if salario_float <= 0:
            raise ValueError("El salario debe ser un número positivo mayor a 0.")
        return salario_float
    except ValueError:
        raise ValueError("El salario debe ser un número decimal válido.")

def validar_id(valor, nombre_campo="ID"):
    try:
        valor = int(valor)
        if valor <= 0:
            raise ValueError(f"{nombre_campo} debe ser un número entero mayor a 0.")
    except Exception:
        raise ValueError(f"{nombre_campo} debe ser un número entero válido.")
    return valor

def validar_descripcion(descripcion, min_length=5):
    if not descripcion or len(descripcion) < min_length:
        raise ValueError(f"La descripción es obligatoria y debe tener al menos {min_length} caracteres.")

def validar_horas(horas):
    try:
        horas = float(horas)
        if horas <= 0:
            raise ValueError("Las horas deben ser un número positivo.")
    except Exception:
        raise ValueError("Las horas deben ser un número decimal válido.")
    return horas
