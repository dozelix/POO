# EV2

Este proyecto implementa una arquitectura orientada a objetos para la gestión de empleados, departamentos, proyectos y registros de tiempo, siguiendo una clara separación entre lógica de negocio y acceso a datos.

## Estructura del proyecto

- `app.py`: Punto de entrada principal de la aplicación.
- `dominio/`: Entidades del dominio y lógica de negocio (`empleado.py`, `departamento.py`, `proyecto.py`, etc.).
- `datos/`: Acceso a datos y persistencia (`repositorio.py`).


## Instalación

Clona el repositorio y navega a la carpeta del proyecto:

**En Windows (CMD o PowerShell):**
```bat
git clone <url-del-repositorio>
cd EV2
```

**En Linux/Mac:**
```bash
git clone <url-del-repositorio>
cd EV2
```

No se requieren dependencias externas ni instalación de paquetes adicionales.


## Ejecución

Para ejecutar la aplicación:

**En Windows:**
```bat
python app.py
```

**En Linux/Mac:**
```bash
python3 app.py
```

> **Nota:** Asegúrate de tener Python 3 instalado y agregado al PATH. Si tienes varios Python instalados, usa el comando `py` o `python3` según corresponda.


## Patrones y convenciones

- Lógica de negocio en `dominio/`, acceso a datos en `datos/`.
- Clases y archivos con nombres descriptivos en español.
- No se utiliza framework web ni ORM externo.
- Las rutas de los archivos usan `/` (slash), pero en Windows puedes navegar normalmente con `cd dominio` o `cd datos`.


## Ejemplo de uso del repositorio

```python
from datos.repositorio import repositorio
repo = repositorio()
empleados = repo.db_obtener_empleados()
```

> **Nota para Windows:** Si ejecutas scripts desde subcarpetas, asegúrate de que el directorio de trabajo sea el raíz del proyecto para que los imports funcionen correctamente.

## Autoría

- Nombre: [Tu Nombre]
- Contacto: [Tu Email]
