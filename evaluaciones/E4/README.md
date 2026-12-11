# Evaluación 4 — snapshot histórico

Primera app de escritorio desarrollada en equipo (ámbito académico):
gestión de destinos, paquetes y reservas de viaje con usuarios, en
Tkinter + MySQL, organizada en `modelos/`, `persistencia/`,
`servicio_negocio/` y `ui/`. Es una foto del repo original; no recibe
mantenimiento en este monorepo (la progresión de E3 siguió en E4 según su
descripción original).

- Origen: [`dozelix/POO-E4`](https://github.com/dozelix/POO-E4), commit
  `912cfd4` (2025-12-15).
- Su README original quedó en [`README-evaluacion.md`](README-evaluacion.md);
  instrucciones de IA del equipo en `Gemini_Instrucciones.md`.
- **Configuración**: el `config.json` con password y API key quedó fuera a
  propósito. Para correrla, copia [`config.example.json`](config.example.json)
  como `config.json` local (está en el `.gitignore` raíz) con tus valores.
  Dependencias en `requirements.txt`; entry point `app.py`.
- Las credenciales publicadas en el repo original deben rotarse/revocarse.
