# Guardia de Marina Deportiva · Error 502

## Síntoma

Caddy responde 502 al consultar la marina. Anota la hora, el nombre solicitado y el código recibido. Comprueba también si el marcador responde en el puerto 8361.

## Verificación

Desde partida ejecuta `docker compose ps -a` y `docker compose logs --tail 60 app proxy`. Consulta `curl --resolve marina-deportiva.localhost:8361:127.0.0.1 http://marina-deportiva.localhost:8361/api/health`. Comprueba que la base esté sana y que Caddy apunte a app en el puerto 8000.

## Acciones

Si el destino del proxy es incorrecto, corrige el bloque de la marina, valida la configuración con `docker compose exec proxy caddy validate --config /etc/caddy/Caddyfile` y recárgala con `docker compose exec proxy caddy reload --config /etc/caddy/Caddyfile`. Si el fallo comenzó tras un despliegue, revisa los logs de migración y recupera la última imagen sana desde el registro.

## Escalamiento

Si persiste el 502, entrega a la persona responsable de infraestructura la hora de inicio, las versiones y el fragmento de log pertinente, omitiendo credenciales.

## Cierre

Comprueba el estado healthy, repite la prueba de humo por el proxy y registra la causa, el tiempo de recuperación y el cambio aplicado.
