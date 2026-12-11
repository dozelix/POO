# ADR-0001 — Identificadores en inglés, textos en español

- Estado: aceptado (2026-12-11, refactor académico)

## Contexto

El código original usaba nombres en español en minúscula (`empleado`,
`repositorio`), contra PEP8. El repo ahora es material de consulta para
nuevos estudiantes: debe modelar la convención estándar.

## Decisión

Identificadores en inglés y convención PEP8 (`Employee`, `EmployeeService`,
`add_employee`). Los textos visibles (UI, mensajes de validación, docs)
permanecen en español porque el material es para estudiantes hispanohablantes.

## Consecuencias

- Se rompe la API pública del código anterior (nombres de clases/módulos):
  aceptable porque no hay consumidores externos; el único entry point es `app.py`.
- `docs/domain/GLOSSARY.md` traduce cada término para no perder al lector.
