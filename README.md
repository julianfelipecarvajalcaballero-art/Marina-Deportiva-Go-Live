# Marina Deportiva · Operación Go-Live

Marina Deportiva fue el dominio que me asignaron para el reto de implantación. Tomé la embarcación como punto de partida: en la base de datos puedo consultar quién es su titular, en qué amarre está y qué servicio tiene asignado.

Elegí trabajar con SDD para definir de antemano cómo comprobar cada misión. Por ejemplo, para dar por recuperada la marina después del incidente, la huella de los datos restaurados tenía que coincidir con la original. El verificador confirmó la coincidencia y registró un tiempo de recuperación de 10 segundos.

## Entrega

- [Informe oficial sellado](informe-marina-deportiva.md)
- [Especificación SDD y criterios de aceptación](Especificacion-SDD.md)
- [Bitácora](partida/bitacora.md), [procedimiento de guardia para errores 502](partida/runbook.md) y [evidencias por misión](partida/evidencias/)
- [Paquete de evidencias descargable](Marina-Deportiva-evidencias.zip)

## Implementación

La aplicación 1.1.0 permite registrar embarcaciones y consultar sus titulares, amarres y servicios desde el navegador. El formulario y el listado usan la API de la marina y la tabla PostgreSQL `embarcaciones`. El amarre es único. La ruta `/api/health` comprueba que la aplicación puede leer esa tabla. [Interfaz](partida/web/) · [API](partida/api/main.py)

El informe sellado corresponde al ejercicio original de despliegue y rollback a 1.0.0. Los 10 segundos son el RTO medido durante la recuperación automatizada con `scripts/recuperar.sh`, después de ensayar el respaldo. El tiempo de preparación y el ensayo ocurrieron antes de iniciar ese cronómetro.

La carpeta `partida/` conserva la configuración final, la migración SQL, el marcador y la entrega 1.0.1 usada para practicar el rollback. En `scripts/` se conservan los scripts de la sesión. Usan las rutas de la copia local del curso y corresponden a fases concretas de la partida. El simulacro final vacía la base sintética antes de restaurarla.

## Comprobar el sello

Desde la raíz de este repositorio, con Bash y Git:

```bash
git clone https://github.com/ergrato-dev/bc-implantacion.git curso
git -C curso checkout 8be7ef1aa1bb0509101f561be8736b59066b53ab
bash curso/bootcamp/reto-final/reto sello informe-marina-deportiva.md
```

Para generar otra partida, seguir las instrucciones del curso y ejecutar `./reto iniciar "Marina Deportiva"` en un entorno independiente. El generador crea las credenciales y el estado de esa partida. Para consultar esta entrega basta con abrir el informe y las evidencias.

Material del curso utilizado bajo su [licencia MIT](LICENCIA-bootcamp.txt). [Reto original](https://github.com/ergrato-dev/bc-implantacion/tree/8be7ef1aa1bb0509101f561be8736b59066b53ab/bootcamp/reto-final)
