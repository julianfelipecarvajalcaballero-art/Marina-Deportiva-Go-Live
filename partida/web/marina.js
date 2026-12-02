const form = document.querySelector("#registro");
const estado = document.querySelector("#estado");
const aviso = document.querySelector("#aviso");
const tbody = document.querySelector("tbody");

function fila(barco) {
  const row = document.createElement("tr");
  for (const campo of ["nombre", "titular", "amarre", "servicio"]) {
    const cell = row.insertCell();
    cell.textContent = barco[campo];
  }
  return row;
}

async function cargar() {
  try {
    const respuesta = await fetch("/api/embarcaciones", {cache: "no-store"});
    if (!respuesta.ok) throw new Error();
    const barcos = await respuesta.json();
    tbody.replaceChildren(...barcos.map(fila));
    estado.textContent = barcos.length ? "" : "Aún no hay embarcaciones registradas.";
  } catch {
    estado.textContent = "No se pudo actualizar el listado. Recarga la página para intentarlo de nuevo.";
  }
}

form.addEventListener("submit", async (evento) => {
  evento.preventDefault();
  const boton = form.querySelector("button");
  boton.disabled = true;
  aviso.textContent = "Guardando…";
  try {
    const respuesta = await fetch("/api/embarcaciones", {
      method: "POST",
      headers: {"Content-Type": "application/json"},
      body: JSON.stringify(Object.fromEntries(new FormData(form)))
    });
    if (respuesta.status === 409) throw new Error("Ese amarre ya está ocupado. Elige otro.");
    if (respuesta.status === 422) throw new Error("Revisa los campos y evita valores en blanco.");
    if (!respuesta.ok) throw new Error("No se pudo guardar la embarcación.");
    const barco = await respuesta.json();
    aviso.textContent = barco.nombre + " se registró en el amarre " + barco.amarre + ".";
    form.reset();
    await cargar();
  } catch (error) {
    aviso.textContent = error instanceof TypeError ? "Comprueba la conexión y actualiza el listado." : error.message;
  } finally {
    boton.disabled = false;
  }
});

cargar();

async function mostrarVersion() {
  const version = document.querySelector("#version");
  try {
    const respuesta = await fetch("/api/version", {cache: "no-store"});
    if (!respuesta.ok) throw new Error();
    version.textContent = (await respuesta.json()).version;
  } catch {
    version.textContent = "No disponible";
  }
}
mostrarVersion();
