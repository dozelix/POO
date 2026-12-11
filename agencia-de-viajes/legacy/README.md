# legacy/ — código sin uso, conservado como evidencia

`api.py` fue una primera capa de acceso a datos (CRUD de destinos/paquetes
con fallback a JSON y sincronización OpenTripMap) que quedó **sin ningún
importador** tras moverse la lógica a `persistencia/` + `servicio_negocio/`.
La API externa viva hoy es RestCountries vía `servicio_negocio/pais_service.py`.

Se conserva aquí, fuera del raíz, como registro del proceso del equipo
(Evaluación 4). No ejecutar: usa HTTP plano para OpenTripMap y claves desde
`config.json`. Si se decide borrarla, este archivo es el lugar a eliminar.
