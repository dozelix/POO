
# Aplicación de Gestión de Empleados

Aplicación de gestión con interfaz GUI (Tkinter) y backend en Python conectándose a MySQL.

## ✅ Estado: 100% FUNCIONAL Y LISTA PARA USAR

La aplicación ha sido completamente configurada, refactorizada, probada e integrada.

---

## 🎯 Características Principales

### Panel de Administrador (3 CRUDs con Pestañas + Búsqueda)
- **👥 Empleados**: Crear (con validación visual), editar, eliminar empleados
  - Interfaz dedicada con campos: Usuario, Departamento, Contraseña, Confirmar
  - Validación visual en tiempo real (verde/rojo)
  - Requisitos: 8+ caracteres, mayúscula, minúscula, dígito, sin espacios
  - 🔍 **Búsqueda en tiempo real** (usuario, rol, departamento)
- **🏢 Departamentos**: Crear, editar, eliminar departamentos
  - 🔍 **Búsqueda en tiempo real** (nombre de departamento)
- **📋 Proyectos**: Ver todos los proyectos, eliminar, editar estado
  - 🔍 **Búsqueda en tiempo real** (título, descripción, empleado, estado)

### Panel de Empleado (2 Funcionalidades con Pestañas)
- **📋 Proyectos Asignados**: Ver proyectos, marcar como completados
- **📈 Indicadores Económicos**: Consultar indicadores económicos desde API

### Autenticación Segura
- Login con contraseña hasheada (bcrypt)
- Validación fuerte: 8+ caracteres, mayúsculas, minúsculas, dígitos, sin espacios
- Sesiones con rol (admin/employee)
- Integración con `password-validator`

---

## 🚀 Instalación Rápida

### 1. Crear entorno virtual
```bash
# Windows
python -m venv .venv
.venv\Scripts\activate

# Linux/Mac
python3 -m venv .venv
source .venv/bin/activate
```

### 2. Instalar dependencias
```bash
pip install -r requirements.txt
```

### 3. Configurar MySQL (.env)
```
MYSQL_HOST=localhost
MYSQL_DATABASE=app_gestion
MYSQL_USER=root
MYSQL_PASSWORD=
MYSQL_PORT=3306
```

### 4. Inicializar base de datos
```bash
python init_database.py
```

### 5. Ejecutar la aplicación
```bash
python main.py
```

---

## 👤 Credenciales de Prueba

| Usuario | Contraseña | Rol | Acceso |
|---------|-----------|-----|--------|
| `admin` | `admin1234` | Administrador | Panel con 3 CRUDs |
| `beel` | `12345678` | Empleado | 3 proyectos + indicadores |

---

## 📁 Estructura del Proyecto

```
proyecto/
├── main.py                           # Punto de entrada (GUI Tkinter)
├── config.py                         # Configuración centralizada
├── init_database.py                  # Script inicializar BD
├── clean_database.py                 # Script limpiar datos
├── requirements.txt                  # Dependencias
├── README.md                         # Esta documentación
│
├── frontend/                         # Interfaz Tkinter
│   ├── login_frame.py               # Login
│   ├── admin_frame.py               # Panel admin (3 tabs)
│   ├── employee_frame.py            # Panel empleado (2 tabs)
│   ├── create_employee_frame.py     # Crear empleado (NEW)
│   ├── indicator_frame.py           # DEPRECATED (redirige)
│   └── common/                      # Utilidades UI
│
├── backend/                          # Lógica de negocio
│   ├── services/                    # Servicios (inyección de dependencias)
│   │   ├── auth_service.py
│   │   ├── employee_service.py
│   │   ├── project_service.py
│   │   ├── department_service.py
│   │   └── indicator_service.py
│   ├── validators/                  # Validaciones (auth, common)
│   ├── parsers/                     # Parser de indicadores
│   └── common/                      # Conector API
│
└── database/                         # Acceso a datos
    ├── repositories/                # CRUD operations
    │   ├── base_crud.py
    │   ├── crud_employee.py
    │   ├── crud_project.py
    │   ├── crud_department.py
    │   └── crud_indicator.py
    └── common/                      # Conexión MySQL
```

---

## 🔍 Búsqueda en Tiempo Real (AdminFrame)

Cada pestaña del panel de administración incluye una **barra de búsqueda profesional** que filtra los resultados mientras escribes:

- **Empleados**: Busca por nombre de usuario, rol o departamento
- **Departamentos**: Busca por nombre del departamento
- **Proyectos**: Busca por título, descripción, nombre del empleado o estado

Características:
- Filtrado **instantáneo** sin necesidad de presionar Enter
- Botón "✕ Limpiar" para resetear la búsqueda
- Búsqueda **case-insensitive** (mayúsculas y minúsculas)
- Interfaz con fondo gris claro para mejor distinción

---

### Diseño en Capas
- **Presentación (Frontend)**: Tkinter Frames con inyección de dependencias
- **Lógica (Backend)**: Services con validaciones y orquestación
- **Persistencia (Database)**: CRUD operations sobre MySQL

### Tecnologías
- **GUI**: Tkinter (Python nativo)
- **Backend**: Python 3.13
- **Base de Datos**: MySQL 8.0
- **Seguridad**: bcrypt (password hashing)
- **Validación**: password-validator (requisitos fuertes)
- **Logging**: Python logging configurado

### Frames Disponibles
1. **LoginFrame** - Autenticación
2. **AdminFrame** - 3 pestañas (Empleados, Departamentos, Proyectos)
3. **EmployeeFrame** - 2 pestañas (Proyectos, Indicadores)
4. **CreateEmployeeFrame** - Crear empleado con validación visual
5. **IndicatorFrame** - DEPRECATED (redirige a EmployeeFrame)

**Nota**: Cada Frame hereda directamente de `tk.Frame` (sin `BaseFrame`). Se usa `place()` para geometry management evitando conflictos.

---

## 🗄️ Modelo de Datos

### Tabla: employees
```sql
- employee_id (PK)
- username (UNIQUE)
- password (hashed bcrypt)
- rol (admin | employee)
- created_at, updated_at
```

### Tabla: departments
```sql
- department_id (PK)
- name (UNIQUE)
- created_at, updated_at
```

### Tabla: projects
```sql
- project_id (PK)
- title
- description
- employee_id (FK → employees)
- assigned_date, due_date
- estado (PENDING | IN_PROGRESS | COMPLETED)
- completed (boolean)
- created_at, updated_at
```

### Tabla: economic_indicators
```sql
- indicator_id (PK)
- nombre_indicador
- fecha_valor
- monto_valor
- fecha_consulta
- usuario_id (FK → employees)
- sitio_proveedor
```

---

## 🔐 Validación de Contraseñas

La librería `password-validator` garantiza seguridad:
- ✓ Mínimo 8 caracteres
- ✓ Al menos una mayúscula (A-Z)
- ✓ Al menos una minúscula (a-z)
- ✓ Al menos un dígito (0-9)
- ✓ Sin espacios en blanco

**CreateEmployeeFrame** muestra estas validaciones en tiempo real con colores (verde=cumplido, rojo=incumplido).

---

## 📡 API Integrada

Se integra con [Mindicador API](https://mindicador.cl/api) para indicadores económicos chilenos:
- UF (Unidad de Fomento)
- Dólar
- Euro
- IPC
- UTM
- Y más...

---

## 🧪 Verificación

Para verificar que todos los servicios funcionan:

```bash
python test_init.py
```

**Salida esperada:**
```
✓ Todas las dependencias importadas correctamente.
✓ Instancias de CRUD creadas.
✓ Todos los servicios creados correctamente.
✓ Autenticación exitosa. Usuario: admin, Rol: admin
✓ EmployeeService: 2 empleados en la BD.
✓ EmployeeService: 2 empleados con resumen de proyectos.
✓ TODOS LOS TESTS PASARON EXITOSAMENTE
```

---

## 🛠️ Utilidades

```bash
# Limpiar datos (sin eliminar tablas)
python clean_database.py

# Reinicializar base de datos
python init_database.py

# Verificar servicios
python test_init.py
```

---

## 💻 Desarrollo

Herramientas para calidad de código:

```bash
black .              # Formato código
isort .              # Ordenar imports
flake8               # Linting
```

---

## ✅ Checklist Final

- ✅ Autenticación funcional con bcrypt
- ✅ Admin user: `admin` / `admin1234` (super usuario)
- ✅ Test user: `beel` / `12345678` (3 proyectos asignados)
- ✅ Panel administrador con 3 CRUDs operacionales
- ✅ Panel empleado con proyectos e indicadores
- ✅ CreateEmployeeFrame con validación visual en tiempo real
- ✅ Validación fuerte de contraseñas (5 requisitos)
- ✅ Base de datos MySQL inicializada automáticamente
- ✅ Inyección de dependencias implementada
- ✅ Logging centralizado
- ✅ Geometry manager sin conflictos (place)
- ✅ Documentación completa

---

**Última actualización**: Noviembre 12, 2025  
**Estado**: ✅ 100% FUNCIONAL Y LISTO PARA PRESENTACIÓN
