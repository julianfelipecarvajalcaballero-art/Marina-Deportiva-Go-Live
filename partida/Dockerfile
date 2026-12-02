# Imagen de tu sistema: la app de referencia más las migraciones de tu dominio.
# Construir: docker compose build app
FROM reto-base:1

COPY migraciones/ ./marina_migrations/
COPY api/main.py ./app/main.py
COPY web/ ./marina_web/

ARG APP_VERSION=dev
ENV APP_VERSION=${APP_VERSION}
