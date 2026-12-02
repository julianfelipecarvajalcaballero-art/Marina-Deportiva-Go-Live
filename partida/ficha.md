# Ficha de misión — Marina Deportiva

| Dato | Valor |
|---|---|
| Dominio | Marina Deportiva |
| Identificador (slug) | `marina-deportiva` |
| Base de datos | `marina_deportiva` |
| Usuario dueño de la base | `marina_deportiva_app` |
| Contraseña de la base | está en `compose.yaml` (misión 6: sácala de ahí) |
| Tu app a través del proxy | http://marina-deportiva.localhost:8361 |
| Marcador web | http://marcador.localhost:8361 |
| Registro de imágenes | `localhost:9361` |
| Rol de respaldo (misión 6) | `respaldo_marina_deportiva` |
| Repositorio restic (misión 6) | `respaldos/restic` (contraseña: `RESTIC_PASSWORD` en `.env`) |
| Rotación de logs (misión 8) | `max-size: 5m`, `max-file: 5` |
| Incidente del runbook (misión 8) | el proxy devuelve 502 Bad Gateway |
