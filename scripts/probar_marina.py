import http.client
import json
import subprocess
import uuid

def request(path, payload=None):
    conn = http.client.HTTPConnection("127.0.0.1", 8361, timeout=8)
    conn.request("GET" if payload is None else "POST", path,
                 None if payload is None else json.dumps(payload),
                 {"Host": "marina-deportiva.localhost", "Content-Type": "application/json"})
    response = conn.getresponse()
    body = response.read()
    conn.close()
    return response.status, body

status, html = request("/")
assert status == 200 and b"Marina Deportiva" in html and b"Biblioteca" not in html
for path in ("/marina.js", "/marina.css"):
    assert request(path)[0] == 200
assert json.loads(request("/api/version")[1])["version"] == "1.1.0"
assert request("/api/libros")[0] == 404
assert json.loads(request("/openapi.json")[1])["info"]["title"] == "Marina Deportiva"
assert json.loads(request("/api/health")[1])["status"] == "ok"
original = json.loads(request("/api/embarcaciones")[1])
assert any(b["nombre"] == "Brisa del Sur" and b["amarre"] == "A-12" for b in original)
barco = dict(nombre="Verificación temporal", titular="Control local",
             amarre="T"+uuid.uuid4().hex[:8].upper(), servicio="Revisión")
status, body = request("/api/embarcaciones", barco)
assert status == 201
ident = int(json.loads(body)["id"])
try:
    assert any(b["id"] == ident for b in json.loads(request("/api/embarcaciones")[1]))
    assert request("/api/embarcaciones", barco)[0] == 409
    assert request("/api/embarcaciones", dict(barco,nombre=" "))[0] == 422
finally:
    subprocess.run(["docker","compose","exec","-T","db","psql","-v","ON_ERROR_STOP=1",
                    "-U","marina_deportiva_app","-d","marina_deportiva","-c",
                    f"DELETE FROM embarcaciones WHERE id={ident} AND amarre='{barco['amarre']}'"],
                   check=True)
assert json.loads(request("/api/embarcaciones")[1]) == original
print(f"Interfaz y API 1.1.0 verificadas: {len(original)} embarcaciones, alta 201, conflicto 409 y validación 422.")
