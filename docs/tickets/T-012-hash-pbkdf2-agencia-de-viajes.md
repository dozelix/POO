# T-012 — Hash de contraseñas PBKDF2 en Agencia de Viajes (E4)

- Estado: completado (2026-12-11)
- App: `agencia-de-viajes/` (solo esta app)
- Seam: `tests/test_oop.py` (hash/verificación puros + upgrade con repo fake)

## Contexto

`Usuario` usaba SHA-256 sin sal (`modelos/usuario.py`), marcado fuera de
alcance en T-010 por compatibilidad. Los datos de estas apps son ficticios
de demostración (no hay usuarios reales), así que migrar es seguro; y con
verificación dual ni siquiera hace falta resetear una BD local ya sembrada:
el primer login con un hash legado lo rehashea a PBKDF2 automáticamente.

## Slice

- `Usuario.hash_password`: PBKDF2-HMAC-SHA256, 600.000 iteraciones, sal
  aleatoria 16 bytes (stdlib), formato
  `pbkdf2_sha256$<iteraciones>$<sal_hex>$<hash_hex>`.
- `Usuario.verify_password`: si el stored no trae el prefijo nuevo, valida
  contra el SHA-256 legado (`hmac.compare_digest` en ambos casos).
  `Usuario.es_hash_legado(stored)` público para el servicio.
- `UsuarioService.autenticar_usuario`: tras login OK con hash legado,
  rehashea y persiste vía el método nuevo
  `UsuarioRepository.actualizar_password_hash` (best-effort: si falla, el
  login igual entra y se reintentará en el próximo).

## Criterios de aceptación

- Given dos hashes de la misma contraseña
- When los comparo
- Then son distintos (sal distinta) y ambos verifican

- Given un usuario con hash SHA-256 legado en un repo fake
- When autentica con la contraseña correcta
- Then entra y el repo recibe el nuevo hash PBKDF2 para persistir

## Resultado (2026-12-11)

- PBKDF2-HMAC-SHA256 (600.000 iteraciones, sal 16 bytes) con verificacion
  dual legado/nuevo y upgrade automatico al login (best-effort).
- `UsuarioRepository.actualizar_password_hash` nuevo.
- Tests: formato con sal (hashes distintos), verificacion legada y upgrade
  con repo fake — suite de la app en verde (12 passed junto a T-011).

## Fuera de alcance

- Cambiar el largo mínimo de contraseña (sigue en 8, en el servicio)
- Tocar los hashes de E3 (usa bcrypt ya; sistema distinto, sin código común)
