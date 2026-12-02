#!/usr/bin/env bash
set -euo pipefail
base=$(cd "$(dirname "$0")" && pwd)
cd "$base/reto/bootcamp/reto-final/partida"
dc() { docker compose "$@"; }
paso() { python3 "$base/operar.py" "$@"; }
verificar() { bash ../reto verificar > "evidencias/verificacion-$1.txt"; grep -E '🎉|Nivel:' "evidencias/verificacion-$1.txt"; }
sql() { dc exec -T db psql -U marina_deportiva_app -d marina_deportiva -v ON_ERROR_STOP=1 "$@"; }
restic_() { docker run --rm -i --user "$(id -u):$(id -g)" -v "$PWD/respaldos:/r" --env-file .env restic/restic:0.19.1 --no-cache -r /r/restic "$@"; }
url=http://marina-deportiva.localhost:8361
resolve=marina-deportiva.localhost:8361:127.0.0.1
if [[ $1 == primera ]]; then
  paso inicio
  verificar 2
  dc up -d --build app
  for i in {1..40}; do curl -fsS -o /dev/null http://localhost:8361 2>/dev/null || true; if dc exec -T app python -c "import urllib.request;print(urllib.request.urlopen('http://localhost:8000/api/version').read())" 2>/dev/null; then break; fi; sleep 1; done
  sql -c 'TABLE schema_migrations' -c 'SELECT nombre, amarre, servicio FROM embarcaciones ORDER BY id' > evidencias/liberacion.txt
  paso proxy
  verificar 3
  dc exec -T proxy caddy reload --config /etc/caddy/Caddyfile
  curl -fsS --resolve "$resolve" "$url/api/health" > evidencias/proxy.json
  paso salud
  verificar 4
  dc up -d --wait app
  CURL_OPTS="--resolve $resolve" bash ../../../referencia/scripts/smoke-test.sh "$url" > evidencias/smoke.txt
  paso secreto
  verificar 5
  dc up -d --wait
  sql -c 'CREATE ROLE respaldo_marina_deportiva LOGIN' -c 'GRANT SELECT ON ALL TABLES IN SCHEMA public TO respaldo_marina_deportiva' -c 'GRANT SELECT ON ALL SEQUENCES IN SCHEMA public TO respaldo_marina_deportiva'
fi
if [[ $1 == primera || $1 == respaldo ]]; then
  restic_ init
  dc exec -T db pg_dump -U respaldo_marina_deportiva -Fc marina_deportiva | restic_ backup --stdin --stdin-filename marina_deportiva.dump
  restic_ check --read-data > evidencias/respaldo.txt
  restic_ dump latest marina_deportiva.dump | dc exec -T db pg_restore -l > evidencias/contenido-respaldo.txt
  paso registro
  verificar 6
  docker tag marina-deportiva:1.0.0 localhost:9361/marina-deportiva:1.0.0
  docker push localhost:9361/marina-deportiva:1.0.0
  cp entrega-1.0.1/003_mejora.sql migraciones/
  dc build app && dc push app && dc up -d app
  for i in {1..30}; do if dc logs app | grep -qi 'syntax error'; then break; fi; sleep 1; done
  dc logs --no-color app > evidencias/fallo-1.0.1.txt
  grep -qi 'syntax error' evidencias/fallo-1.0.1.txt
  inicio=$(date +%s)
  paso rollback
  mv migraciones/003_mejora.sql "$base/003_retirada.sql"
  dc pull app && dc up -d --wait app
  curl -fsS --resolve "$resolve" "$url/api/version" > evidencias/rollback.json
  paso logs "$(( $(date +%s) - inicio ))"
  verificar 7
  dc up -d --wait app
  paso guardia
  verificar 8
fi
