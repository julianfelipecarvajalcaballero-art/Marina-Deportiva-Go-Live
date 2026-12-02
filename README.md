# Marina Deportiva · Operación Go-Live

Marina Deportiva fue el dominio que me asignaron para el reto de implantación. Tomé la embarcación como punto de partida: en la base de datos puedo consultar quién es su titular, en qué amarre está y qué servicio tiene asignado.

En el simulacro final recuperé la base desde el respaldo. El verificador confirmó que la huella de los datos coincidía con la original y registró un tiempo de recuperación de 10 segundos.

## Entrega

- [Informe oficial sellado](informe-marina-deportiva.md)
- [Bitácora](partida/bitacora.md), [procedimiento de guardia para errores 502](partida/runbook.md) y [evidencias por misión](partida/evidencias/)
- [Paquete de evidencias descargable](Marina-Deportiva-evidencias.zip)

## Implementación

La aplicación 1.1.0 permite registrar embarcaciones y consultar sus titulares, amarres y servicios desde el navegador. El formulario y el listado usan la API de la marina y la tabla PostgreSQL `embarcaciones`. El amarre es único. La ruta `/api/health` comprueba que la aplicación puede leer esa tabla. [Interfaz](partida/web/) · [API](partida/api/main.py)

El informe sellado corresponde al ejercicio original de despliegue y rollback a 1.0.0. Los 10 segundos son el RTO medido durante la recuperación automatizada con `scripts/recuperar.sh`, después de ensayar el respaldo. El tiempo de preparación y el ensayo ocurrieron antes de iniciar ese cronómetro.

La carpeta `partida/` conserva la configuración final, la migración SQL, el marcador y la entrega 1.0.1 usada para practicar el rollback. En `scripts/` se conservan los scripts de la sesión. Usan las rutas de la copia local del curso y corresponden a fases concretas de la partida. El simulacro final vacía la base sintética antes de restaurarla.

## Comprobar el sello

La última línea del informe contiene el sello que generó el curso. El verificador vuelve a calcular una huella del contenido y la compara con esa línea. Así el instructor puede comprobar que el archivo entregado conserva el contenido con el que se generó.

Desde la raíz del repositorio, en una terminal Bash de Linux o WSL, ejecuta:

```bash
bash curso/bootcamp/reto-final/reto sello informe-marina-deportiva.md
```

El resultado esperado es «Sello válido». La comprobación funciona sin Docker y sin descargar otro repositorio.

## Material oficial del reto

La carpeta `curso/` incluye los [enunciados de las nueve misiones](curso/bootcamp/reto-final/misiones/), la [plantilla](curso/bootcamp/reto-final/plantilla/), la [rúbrica](curso/bootcamp/reto-final/rubrica-evaluacion.md), la [presentación](curso/bootcamp/reto-final/presentacion.html), el [marcador](curso/bootcamp/reto-final/marcador/) y la [aplicación de referencia](curso/referencia/). Corresponden a la versión del curso utilizada en la partida. La implementación y las evidencias de Marina Deportiva están en [partida/](partida/).

Material del curso utilizado bajo su [licencia MIT](LICENCIA-bootcamp.txt). [Reto original](https://github.com/ergrato-dev/bc-implantacion/tree/8be7ef1aa1bb0509101f561be8736b59066b53ab/bootcamp/reto-final)
