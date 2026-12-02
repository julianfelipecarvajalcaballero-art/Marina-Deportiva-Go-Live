# Marina Deportiva · Operación Go-Live

## Alcance y diseño

Desplegar la aplicación de referencia del bootcamp con PostgreSQL, Caddy y un registro local. La migración 002 incorpora la entidad embarcación del proyecto móvil. Cada registro tendrá identificador, nombre, titular ficticio, amarre, servicio e imagen. Los datos de prueba permiten reconocer una embarcación después de desplegar y restaurar el sistema.

## Criterios de aceptación

| Misión | Comportamiento esperado | Comprobación |
|---|---|---|
| 1. Plataforma | El operador conoce los recursos disponibles y sus limitaciones. | Conservar la salida completa del script oficial y explicar el resultado. |
| 2. Datos | La migración crea embarcaciones en una base vacía, sin depender de libros. | Aplicar SQL con parada por error y contar al menos cinco filas sintéticas. |
| 3. Liberación | La aplicación arranca en 1.0.0 y registra la migración 002. | Consultar la versión y schema_migrations. |
| 4. Proxy | El nombre de Marina Deportiva llega al servicio correcto. | Consultar /api/health a través de Caddy y comprobar el marcador. |
| 5. Salud | Docker declara healthy a la aplicación y los flujos del curso responden. | Ejecutar la prueba de humo oficial contra el nombre de la ficha y guardar su salida. |
| 6. Respaldo | Compose toma la contraseña del entorno. Un rol de lectura puede generar un respaldo cifrado. | Comprobar permisos, enumerar la instantánea restic y verificar que el archivo se puede leer. |
| 7. Rollback | Tras el fallo real de 1.0.1 se recupera 1.0.0 desde el registro. | Comprobar ambas etiquetas, la imagen en ejecución, la versión y la ausencia de 003 en el historial. |
| 8. Mantenimiento | La rotación de logs y el procedimiento de guardia responden a la ficha. | Inspeccionar el contenedor, revisar las cinco secciones del runbook y auditar las dependencias. |
| 9. Recuperación | Ante el vaciado del simulacro se recuperan los datos anteriores. | Confirmar el respaldo antes del incidente, restaurar, comparar huella y medir el RTO. |

## Flujo SDD y entrega

Tomar cada fila como especificación previa. Observar la situación inicial, aplicar el cambio más pequeño y ejecutar la comprobación en la partida. Registrar los resultados reales para que el aprendiz redacte su bitácora. Ejecutar el verificador oficial al terminar cada misión. Generar el informe con el comando del curso y comprobar su sello sobre el archivo original.
