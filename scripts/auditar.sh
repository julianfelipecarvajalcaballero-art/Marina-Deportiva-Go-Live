#!/usr/bin/env bash
set -uo pipefail
cd "$(dirname "$0")/reto/bootcamp/reto-final/partida" || exit 1
docker run --rm -v "$PWD/../../../referencia/api:/api:ro" python:3.13-slim sh -c 'pip install -q pip-audit && pip-audit -r /api/requirements.txt' > evidencias/auditoria.txt 2>&1
estado=$?
grep -Ei 'known vulnerabilit|^Name |^[-=]+|^fastapi |^starlette |^uvicorn ' evidencias/auditoria.txt
exit "$estado"
