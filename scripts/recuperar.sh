#!/usr/bin/env bash
set -euo pipefail
base=$(cd "$(dirname "$0")" && pwd)
cd "$base/reto/bootcamp/reto-final/partida"
dc() { docker compose "$@"; }
sql() { dc exec -T db psql -U marina_deportiva_app -d marina_deportiva -v ON_ERROR_STOP=1 -At "$@"; }
restaurar() { docker run --rm --user "$(id -u):$(id -g)" -v "$PWD/respaldos:/r:ro" --env-file .env restic/restic:0.19.1 --no-cache --no-lock -r /r/restic dump latest marina_deportiva.dump | dc exec -T db pg_restore -U marina_deportiva_app -d "$1" --exit-on-error --single-transaction --clean --if-exists; }
huella() { dc exec -T db psql -U marina_deportiva_app -d "$1" -Atq -v ON_ERROR_STOP=1 <<'SQL' | sha256sum | cut -d' ' -f1
SELECT format('SELECT %L, count(*), md5(coalesce(string_agg(t::text,'','' ORDER BY t::text),'''')) FROM %I t',tablename,tablename) FROM pg_tables WHERE schemaname='public' ORDER BY tablename \gexec
SQL
}
if [[ $1 == ensayo ]]; then
  dc exec -T db createdb -U marina_deportiva_app ensayo_restauracion
  restaurar ensayo_restauracion
  real=$(huella marina_deportiva)
  ensayo=$(huella ensayo_restauracion)
  test "$real" = "$ensayo"
  printf '%s %s\n' "$real" "$ensayo" > evidencias/ensayo.txt
  echo 'Restauración de ensayo verificada'
elif [[ $1 == incidente ]]; then
  test "$(huella marina_deportiva)" = "$(huella ensayo_restauracion)"
  dc stop app
  start=$(date +%s)
  bash ../reto jefe
  test "$(sql -c 'select count(*) from embarcaciones')" = 0
  restaurar marina_deportiva
  test "$(huella marina_deportiva)" = "$(huella ensayo_restauracion)"
  dc up -d --wait app
  test "$(sql -c 'select count(*) from embarcaciones')" = 6
  curl -fsS --resolve marina-deportiva.localhost:8361:127.0.0.1 http://marina-deportiva.localhost:8361/api/health
  python3 "$base/operar.py" recuperada "$(( $(date +%s) - start ))"
  bash ../reto verificar | tee evidencias/verificacion-final.txt
  bash ../reto informe
  bash ../reto sello ../informe-marina-deportiva.md
fi
