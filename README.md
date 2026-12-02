# Marina Deportiva · Operación Go-Live

Entrega del reto final de implantación. La aplicación de referencia usa PostgreSQL y Caddy. La migración 002 incorpora seis embarcaciones sintéticas con su titular, amarre y servicio.

**Resultado:** nueve misiones superadas, 1100 XP y un RTO oficial de 10 segundos. Tras el incidente, la huella de la base restaurada coincidió con la original.

## Entrega

- [Informe oficial sellado](informe-marina-deportiva.md)
- [Especificación SDD y criterios de aceptación](Especificacion-SDD.md)
- [Bitácora](partida/bitacora.md), [procedimiento de guardia para errores 502](partida/runbook.md) y [evidencias por misión](partida/evidencias/)
- [Paquete de evidencias descargable](Marina-Deportiva-evidencias.zip)

## Implementación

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
