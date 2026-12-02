# Bitácora — Marina Deportiva

Escribe en cada sección al menos 15 palabras **tuyas** sobre lo que hiciste, con datos de tu
dominio. Las líneas que empiezan con `>` son la guía y no cuentan. `./reto verificar` no da
por superada una misión con su sección vacía.

## Misión 1 — Reconocimiento

> ¿Tu máquina cumple los requisitos? ¿Qué recurso es el más justo y qué pasaría con el sistema de tu dominio en temporada alta?

Revisé Ubuntu y encontré 16 procesadores, 7793 MB de RAM y 954 GB libres. Los puertos 80 y 443 ya están ocupados, así que uso el 8361 de la ficha para publicar la marina. En temporada alta vigilaría la memoria disponible.

## Misión 2 — Datos del dominio

> ¿Qué tabla creaste y por qué es la entidad central de tu dominio? ¿Cómo comprobarías que una migración real no perdió filas?

Elegí la embarcación porque cada amarre y cada servicio de la marina están asociados a un barco. Para comprobar la migración comparo los seis amarres y sus servicios con los registros de origen, además del total de filas.

## Misión 3 — Liberación

> ¿Qué trampa encontraste al construir o arrancar la versión 1.0.0? ¿Cómo la diagnosticaste?

Encontré que la aplicación buscaba PostgreSQL en localhost dentro de su propio contenedor. Corregí el destino a db y comprobé la versión 1.0.0 y el registro de la migración de embarcaciones.

## Misión 4 — Dominio y proxy

> ¿Qué estaba mal en el proxy? ¿Qué nombre de dominio real usarías para tu sistema y qué registro DNS crearías?

Caddy enviaba el tráfico al puerto 8080 y la aplicación escucha en el 8000. Corregí el destino y consulté la salud por el nombre de la marina. Para producción usaría un subdominio del dominio que controle la organización, por ejemplo marina.example.org, y crearía un registro A hacia la IPv4 pública del proxy.

## Misión 5 — Configuración y pruebas

> ¿Por qué el contenedor no estaba sano? ¿Qué prueba de humo agregarías para tu dominio?

La sonda consultaba /api/salud y esa ruta no existe. Recuperé la sonda de la imagen y pasé las pruebas por el proxy. Agregaría una consulta que compruebe el servicio y el amarre de Brisa del Sur.

## Misión 6 — Seguridad y respaldo

> ¿Dónde quedó la contraseña y por qué ahí? ¿Por qué el rol de respaldo no puede escribir? ¿Cada cuánto respaldarías los datos de tu dominio?

Dejé la contraseña en el archivo local .env y la referencié desde Compose. El rol de respaldo solo necesita leer tablas y secuencias para exportarlas. Haría un respaldo después de cada jornada y antes de cada despliegue.

## Misión 7 — Despliegue con rollback

> ¿Qué falló en la 1.0.1? ¿Cuánto tardaste en volver a la 1.0.0 y cómo lo harías más rápido la próxima vez?

La migración 003 de la versión 1.0.1 falló por la expresión NOT NUL. Volví a la imagen 1.0.0 del registro en 8 segundos. Para reducir ese tiempo probaría la migración en una base temporal antes de publicar.

## Misión 8 — Mantenimiento

> ¿Por qué esos límites de logs? ¿Qué tarea de mantenimiento programarías cada semana para tu sistema?

Apliqué los límites de la ficha para conservar cinco archivos de hasta 5 MB y controlar el consumo de disco. Cada semana revisaría el espacio, la frecuencia de errores 502 y la última restauración de prueba.

## Misión 9 — Jefe final

> ¿Cuánto fue tu RTO? ¿Cuántos datos habrías perdido si el respaldo fuera de ayer? ¿Qué cambiarías del plan de respaldo?

Recuperé las seis embarcaciones y los datos de referencia. La aplicación volvió a responder y comprobé los datos a los 9 segundos. El verificador cerró el incidente con un RTO oficial de 10 segundos y confirmó que la huella coincidía. Con una copia de ayer habría perdido los cambios hechos desde ese respaldo, hasta un día de movimientos de amarres y servicios. Antes de cada despliegue actualizaría el respaldo.

