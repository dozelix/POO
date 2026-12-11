# Metodología de ingeniería de software — POO (monorepo)

Metodología adaptada de Matt Pocock (`to-spec`, `to-tickets`, `implement`,
`code-review`, `domain-modeling`) y Dave Farley (small steps, always
deployable, trunk-based), ejecutada de forma agéntica (ver sección final).

> **Decisión de Samuel (2026-12-11): en este repo no se usa TDD.** No se
> exige test-que-falla-primero. Cada slice se implementa y luego se verifica
> con tests de aceptación/regresión. La caracterización inicial (T-001) es
> solo línea base para refactorizar sin romper comportamiento, no el motor
> de desarrollo de los slices siguientes. Esta decisión de proyecto prima
> sobre la metodología global del agente.

Este repo es académico y lo consultan otros estudiantes: cada artefacto debe
poder leerse como ejemplo del proceso, no solo como resultado.

## Principios

1. **Sin TDD** (decisión de Samuel): el desarrollo va guiado por el ticket;
   al cerrar cada slice se agregan/actualizan los tests de aceptación y
   regresión que verifican sus criterios. Todo slice cierra con la suite
   en verde, aunque los tests se escriban al implementar, no antes.
2. **Caracterización inicial** en código heredado: una sola línea base
   (T-001) que fija el comportamiento actual antes del refactor. Los bugs
   se documentan como tales en el ticket; se corrigen en su propio slice,
   nunca de sorpresa.
3. **Vertical slices**: cada ticket es un camino delgado de punta a punta,
   demostrable, nunca por capas sueltas ("todos los renombres", "todos los
   endpoints").
4. **Historias de usuario** con criterios de aceptación Given/When/Then en la
   spec (`docs/specs/`).
5. **SDD solo con equipo (2+ personas)**: con un solo driver no se
   sobre-documenta; bastan ticket + tests como contrato.
6. **Pequeños pasos, siempre desplegable**: tras cada slice la app debe
   seguir corriendo (`python3 app.py`) y la suite en verde.
7. **Regla de oro**: ningún cambio de código sin ticket y sin seam acordado.
   Si no hay ticket, se crea.

## Artefactos del repo

| Carpeta | Contenido |
|---|---|
| `docs/metodologia/` | Este documento (raíz del monorepo): método de trabajo |
| `docs/adr/` | Decisiones del monorepo (ADR-0005 en adelante) |
| `sistema-gestion-empleados/docs/architecture/` | Arquitectura 4+1 de la app activa |
| `sistema-gestion-empleados/docs/domain/GLOSSARY.md` | Glosario de dominio español ↔ inglés |
| `sistema-gestion-empleados/docs/adr/` | Decisiones de arquitectura de E2 (0001–0004) |
| `sistema-gestion-empleados/docs/specs/` | Historias de usuario y criterios de aceptación |
| `sistema-gestion-empleados/docs/tickets/` | Slices verticales: contrato de cada cambio |

## Flujo por ticket

1. Leer el ticket: historia, seam (dónde se testea), criterios de aceptación.
2. Implementación del slice (pequeña, completa de punta a punta).
3. Tests de aceptación/regresión del slice; suite completa en verde.
4. Reajuste con la suite en verde si algo se rompe; smoke test manual de la UI si aplica.
5. Actualizar el ticket con estado y resultado; actualizar docs si cambió algo.
6. Commit solo a pedido explícito (conventional, en español).

## Definition of done

- Tests de caracterización/regresión en verde (`pytest -q`)
- La app arranca y el flujo del ticket se puede demostrar en la UI
- Sin regresiones fuera del alcance del ticket (los bugs conocidos ajenos
  quedan anotados, no se "aprovecha de arreglar")
- Docs del repo coherentes con el código resultante

## Ingeniería de software agéntica (desde 2026-12-11)

Es la misma metodología, ejecutada con agentes: el conocimiento de
ingeniería (slices, caracterización inicial, tests de aceptación, ADRs) no
cambia; cambia quién ejecuta cada fase. El **agente principal (Saulo)**
orquesta; los subagentes
(`explore`, `general`, `build`, `plan`) ejecutan paquetes acotados y el
principal integra y responde por el resultado.

| Rol | Agente | Responsabilidad en este repo |
|---|---|---|
| Principal / orquestador | Saulo | Spec, tickets, seam, asignación, integración, review final y puerta de calidad |
| Explorador | `explore` | Solo lectura: mapear código, bugs y dependencias antes de un ticket |
| Implementador | `build` / `general` | Ejecuta **un** ticket y deja sus tests de aceptación en verde (sin TDD, por decisión de proyecto) |
| Revisor / QA | `general` (independiente) | Corre la suite y revisa el diff contra los criterios del ticket |
| Planificador | `plan` | Descompone un slice grande en tickets con dependencias |

Reglas de la orquestación:

1. Cada delegación lleva un **paquete**: ticket, seam, criterios de
   aceptación, archivos permitidos y puerta de calidad. Sin paquete no hay
   delegación (equivalente agéntico de la regla de oro).
2. **Un agente = un ticket = un slice.** Nada de ediciones paralelas sobre
   los mismos archivos; si dos slices se tocan, van secuenciales.
3. El subagente devuelve **evidencia** (comandos corridos y su salida), no
   solo conclusiones. El principal verifica antes de integrar.
4. El principal puede ejecutar directo cuando es más rápido (p. ej. la
   caracterización de T-001): delegar es la norma, no una obligación ciega.
5. Modelos de subagentes: solo gratuitos de OpenCode (`opencode/*-free`),
   misma política global. Commits y push: solo a pedido de Samuel.
6. Samuel es el aprobador humano: su puerta de calidad cierra cada slice.

Roles humanos: Samuel revisa y aprueba; Saulo coordina y puede delegar o
ejecutar directo. Los tickets incluyen puerta de calidad explícita.
