"""Registro de embarcaciones de Marina Deportiva."""

import os
from contextlib import asynccontextmanager
from pathlib import Path

import psycopg
from fastapi import FastAPI, HTTPException
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, ConfigDict, Field, field_validator
from psycopg.rows import dict_row

DATABASE_URL = os.environ["DATABASE_URL"]
APP_VERSION = os.environ.get("APP_VERSION", "dev")
MIGRATIONS_DIR = Path(__file__).resolve().parent.parent / "marina_migrations"
STATIC_DIR = Path(__file__).resolve().parent.parent / "marina_web"


def conectar():
    return psycopg.connect(DATABASE_URL, connect_timeout=5)


def aplicar_migraciones():
    """Aplica en orden los archivos migrations/NNN_*.sql que aún no se han aplicado."""
    with conectar() as conn:
        # Candado: si arrancan dos instancias a la vez, solo una aplica migraciones.
        conn.execute("SELECT pg_advisory_lock(20260925)")
        # Se consulta antes de crear: así un rol sin permiso CREATE (semana 6) puede arrancar
        # la app cuando las migraciones ya las aplicó el rol dueño.
        if conn.execute("SELECT to_regclass('schema_migrations')").fetchone()[0] is None:
            conn.execute(
                "CREATE TABLE schema_migrations ("
                " version TEXT PRIMARY KEY, aplicada_en TIMESTAMPTZ NOT NULL DEFAULT now())"
            )
        aplicadas = {fila[0] for fila in conn.execute("SELECT version FROM schema_migrations")}
        for archivo in sorted(MIGRATIONS_DIR.glob("*.sql")):
            if archivo.stem in aplicadas:
                continue
            with conn.transaction():
                conn.execute(archivo.read_text())
                conn.execute("INSERT INTO schema_migrations (version) VALUES (%s)", (archivo.stem,))
            print(f"Migración aplicada: {archivo.stem}", flush=True)


@asynccontextmanager
async def ciclo_de_vida(_app: FastAPI):
    aplicar_migraciones()
    yield


app = FastAPI(title="Marina Deportiva", version=APP_VERSION, lifespan=ciclo_de_vida)


class EmbarcacionNueva(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True)
    nombre: str = Field(min_length=1, max_length=80)
    titular: str = Field(min_length=1, max_length=80)
    amarre: str = Field(min_length=1, max_length=10)
    servicio: str = Field(min_length=1, max_length=40)
    imagen: str = ""

    @field_validator("amarre")
    @classmethod
    def normalizar_amarre(cls, valor: str) -> str:
        return valor.upper()


class Embarcacion(EmbarcacionNueva):
    id: int


@app.get("/api/embarcaciones", response_model=list[Embarcacion])
def listar_embarcaciones():
    with conectar() as conn, conn.cursor(row_factory=dict_row) as cur:
        return cur.execute(
            "SELECT id, nombre, titular, amarre, servicio, imagen FROM embarcaciones ORDER BY id"
        ).fetchall()


@app.post("/api/embarcaciones", response_model=Embarcacion, status_code=201)
def registrar_embarcacion(barco: EmbarcacionNueva):
    try:
        with conectar() as conn, conn.cursor(row_factory=dict_row) as cur:
            return cur.execute(
                "INSERT INTO embarcaciones (nombre, titular, amarre, servicio, imagen) "
                "VALUES (%(nombre)s, %(titular)s, %(amarre)s, %(servicio)s, %(imagen)s) "
                "RETURNING id, nombre, titular, amarre, servicio, imagen",
                barco.model_dump(),
            ).fetchone()
    except psycopg.errors.UniqueViolation:
        raise HTTPException(status_code=409, detail="Ese amarre ya está ocupado.")


@app.get("/api/health")
def health():
    """Verifica que la API responde Y que alcanza la base de datos."""
    try:
        with conectar() as conn:
            conn.execute("SELECT id FROM embarcaciones LIMIT 1")
    except psycopg.Error as error:
        raise HTTPException(status_code=503, detail=f"base de datos no disponible: {error.__class__.__name__}")
    return {"status": "ok", "version": APP_VERSION}


@app.get("/api/version")
def version():
    return {"version": APP_VERSION}


if STATIC_DIR.is_dir():
    app.mount("/", StaticFiles(directory=STATIC_DIR, html=True), name="frontend")


# Migraciones como paso aparte, con el rol dueño de las tablas:
#   docker compose run --rm -e DATABASE_URL=<url del dueño> app python -m app.main
if __name__ == "__main__":
    aplicar_migraciones()
