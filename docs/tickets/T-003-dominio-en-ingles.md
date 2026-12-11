# T-003 — Dominio en inglés PEP8

- Estado: completado (2026-12-11)
- Historia: Spec, Historia 1 · ADR-0001, ADR-0002
- Seam: tests de `tests/test_domain.py` (`Person`, `Employee`, `Administrator`)

## Objetivo

Migrar `dominio/` → `domain/` con nombres PEP8 en inglés, preservando
comportamiento: herencia `Person → Employee/Administrator`, bono
polimórfico (10% / fijo $500.000), edad mínima 18, salario positivo.

## Alcance

- `persona.py→person.py (Person, ABC con calculate_bonus abstracto)`
- `empleado.py→employee.py (Employee)`, `administrador.py→administrator.py`
- `departamento/proyecto/informe/registro_de_tiempo` →
  `department/project/report/time_record` (dataclasses simples)
- Unificar criterios: salario ≤ 0 inválido también en el dominio
  (antes el setter solo rechazaba negativos; la validación de servicio ya
  exigía positivo) y errores siempre `ValueError` con mensaje en español
- Actualizar imports en servicios/datos/ui para mantener la app corriendo

## Criterios de aceptación

- Given los tests de dominio de T-001 portados a la API en inglés
- When corro `pytest tests/test_domain.py`
- Then verde, y `python3 app.py` abre igual que antes

## Fuera de alcance

Errores de mensaje en `utilities/` (T-004), reestructurar repositorios (T-005).
