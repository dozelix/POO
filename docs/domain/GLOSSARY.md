# Glosario de dominio

El código usa identificadores en inglés (ADR-0001); la UI y estos docs, en
español. Esta tabla es el puente para estudiantes que leen el código.

| Español | Inglés (código) | Significado |
|---|---|---|
| Persona | `Person` | Clase base: nombre, correo, edad (18+) |
| Empleado | `Employee` | Persona con salario, dirección, teléfono, fecha de inicio y departamento; bono = 10% del salario |
| Administrador | `Administrator` | Persona con bono fijo de $500.000 (polimorfismo sobre `Employee`) |
| Departamento | `Department` | Unidad organizacional con gerente (`manager_id`) |
| Proyecto | `Project` | Trabajo con nombre, descripción y fecha de inicio |
| Registro de tiempo | `TimeRecord` | Horas trabajadas por un empleado en un proyecto, en una fecha |
| Informe | `Report` | Documento de un administrador: tipo, fecha y contenido |
| Bono | `calculate_bonus()` | Monto extra calculado según la subclase (polimorfismo) |
| Salario | `salary` | Remuneración base mensual, siempre positiva |
| Repositorio | `Repository` | Acceso a datos SQLite de una entidad (capa `data/`) |
| Servicio | `Service` | Lógica de negocio: valida, crea la entidad y delega persistencia |
| Formulario base | `BaseForm` | Formulario Tkinter reutilizable con campos declarados |

Reglas del dominio: nadie menor de 18 (`Person`), el salario debe ser
positivo y las fechas no pueden ser futuras (validación en `utilities/`).
