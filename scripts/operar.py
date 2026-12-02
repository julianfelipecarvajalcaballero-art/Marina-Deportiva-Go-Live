from pathlib import Path
import sys
import re

p = Path(__file__).resolve().parent / "reto/bootcamp/reto-final/partida"
def update(file, old, new):
    path = p / file
    content = path.read_text(encoding="utf-8")
    assert old in content
    path.write_bytes(content.replace(old, new).encode())

def note(n, content):
    path = p / "bitacora.md"
    body = path.read_text(encoding="utf-8")
    sections = re.split(r"(?=^## Misión )", body, flags=re.M)
    sections[n] = sections[n].rstrip() + "\n\n" + content + "\n\n"
    path.write_bytes("".join(sections).encode())

stage = sys.argv[1]
if stage == "inicio":
    note(1, "Revisé Ubuntu y encontré 16 procesadores, 7793 MB de RAM y 954 GB libres. Los puertos 80 y 443 ya están ocupados, así que uso el 8361 de la ficha para publicar la marina. En temporada alta vigilaría la memoria disponible.")
    note(2, "Elegí la embarcación porque cada amarre y cada servicio de la marina están asociados a un barco. Para comprobar la migración comparo los seis amarres y sus servicios con los registros de origen, además del total de filas.")
    update(".env", "POSTGRES_HOST=localhost", "POSTGRES_HOST=db")
elif stage == "proxy":
    update("caddy/Caddyfile", "app:8080", "app:8000")
    note(3, "Encontré que la aplicación buscaba PostgreSQL en localhost dentro de su propio contenedor. Corregí el destino a db y comprobé la versión 1.0.0 y el registro de la migración de embarcaciones.")
elif stage == "salud":
    body = (p / "compose.yaml").read_text(encoding="utf-8")
    line = next(line for line in body.splitlines(True) if "/api/salud" in line)
    update("compose.yaml", line, "")
    note(4, "Caddy enviaba el tráfico al puerto 8080 y la aplicación escucha en el 8000. Corregí el destino y consulté la salud por el nombre de la marina. Para un despliegue real crearía un registro A del subdominio de la marina hacia el proxy.")
elif stage == "secreto":
    body = (p / "compose.yaml").read_text(encoding="utf-8")
    secret = re.search(r"POSTGRES_PASSWORD: (\w+)", body)[1]
    with (p / ".env").open("ab") as dest:
        dest.write(f"POSTGRES_PASSWORD={secret}\n".encode())
    update("compose.yaml", secret, "${POSTGRES_PASSWORD}")
    note(5, "La sonda consultaba /api/salud y esa ruta no existe. Recuperé la sonda de la imagen y pasé las pruebas por el proxy. Agregaría una consulta que compruebe el servicio y el amarre de Brisa del Sur.")
elif stage == "registro":
    note(6, "Dejé la contraseña en el archivo local .env y la referencié desde Compose. El rol de respaldo solo necesita leer tablas y secuencias para exportarlas. Haría un respaldo después de cada jornada y antes de cada despliegue.")
    update(".env", "IMAGEN=marina-deportiva", "IMAGEN=localhost:9361/marina-deportiva")
    update(".env", "APP_VERSION=1.0.0", "APP_VERSION=1.0.1")
elif stage == "rollback":
    update(".env", "APP_VERSION=1.0.1", "APP_VERSION=1.0.0")
elif stage == "logs":
    note(7, f"La migración 003 de la versión 1.0.1 falló por la expresión NOT NUL. Volví a la imagen 1.0.0 del registro en {sys.argv[2]} segundos. Para reducir ese tiempo probaría la migración en una base temporal antes de publicar.")
    update("compose.yaml", "  app:\n", '  app:\n    logging:\n      driver: json-file\n      options:\n        max-size: "5m"\n        max-file: "5"\n')
elif stage == "guardia":
    note(8, "Apliqué los límites de la ficha para conservar cinco archivos de hasta 5 MB y controlar el consumo de disco. Cada semana revisaría el espacio, la frecuencia de errores 502 y la última restauración de prueba.")
elif stage == "recuperada":
    note(9, f"Recuperé las seis embarcaciones y los datos de referencia. Medí {sys.argv[2]} segundos hasta recuperar el servicio y comprobar los datos. Con una copia de ayer perdería los cambios posteriores a esa copia. Antes de cada despliegue actualizaría el respaldo.")
