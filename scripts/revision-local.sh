#!/usr/bin/env bash
set -eo pipefail
cd "$(dirname "$0")"
source <(sed '/^case "${1:-}" in/,$d' reto)
cargar
test "$(sql -c "select count(*) from pg_database where datname='reto_prueba'")" = 0
for n in {1..9}; do
  "m$n"
  echo "Misión $n comprobada"
done
echo "Huella actual: $(huella)"
test "$(huella)" = "$(cat "$E/jefe_huella")"
sql -c 'SELECT count(*) FROM embarcaciones'
dc exec -T db psql -d "$BD" -U "$ROL_RESPALDO" -v ON_ERROR_STOP=1 -Atc "select bool_and(has_table_privilege(current_user,oid,'SELECT') and not has_table_privilege(current_user,oid,'INSERT,UPDATE,DELETE,TRUNCATE')) from pg_class where relnamespace='public'::regnamespace and relkind='r'"
docker run --rm --user "$(id -u):$(id -g)" -v "$P/respaldos:/r:ro" --env-file "$P/.env" "$RESTIC_IMG" --no-lock --no-cache -r /r/restic check --read-data
curl -fsS --resolve "marcador.localhost:$PUERTO:127.0.0.1" "http://marcador.localhost:$PUERTO/estado.json" | python3 -c 'import sys,json;j=json.load(sys.stdin); assert all(m["ok"] for m in j["misiones"]) and j["xp"]==1100; print("Marcador:",j["xp"],j["rto"])'
