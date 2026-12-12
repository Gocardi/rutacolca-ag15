# E5 · Bitácora de IA · HU-RC-21

**Fecha de ejecución:** 13 de diciembre de 2026, hora de Lima.
**Asistente:** Codex en modo agente.
**Datos:** ejemplos ficticios provistos por el laboratorio.

Los nombres y la aprobación de los responsables de especificación, revisión, compuertas y bitácora quedan a cargo del equipo. Esta bitácora registra las acciones observables de la sesión.

## Solicitudes y tareas

| Momento aproximado | Solicitud o consigna de trabajo | Resultado registrado |
| --- | --- | --- |
| 20:16–20:18 | Solicitud del usuario: realizar el laboratorio con detalle usando los recursos de la carpeta y distribuir los commits entre el 10 y el 12 de diciembre. Consigna de análisis: revisar la historia y el borrador por líneas antes de implementar. | Inventario de los entregables, seis criterios Gherkin, hoja con D1–D7, instrucciones de trabajo y diagnóstico del entorno. |
| 20:18–20:20 | Consigna de implementación: usar los casos existentes como oráculo, observar el fallo del borrador y resolver porcentajes, dinero, validación y supervisión. | En rojo, 8 de los 15 casos fallaron en el borrador. La comprobación aislada de porcentajes pasó 8/8. En verde pasaron los 15 casos de la especificación con la versión completa. Las ejecuciones de esos casos usaron el auxiliar de Python estándar. |
| 20:20–20:24 | Consigna de verificación: ejecutar las siete compuertas y conservar salidas verificables. | La red de terminal no resolvió PyPI y el intento de descarga por navegador fue rechazado. Se recuperó Radon 6.0.1 desde la caché local. Se ajustó el verificador para registrar los errores de herramientas y usar cobertura temporal por ejecución. |
| Desde 20:24 | Consigna de revisión: comprobar bordes adicionales, contrastar el borrador con el Anexo A, documentar decisión y preparar propuesta de PR. | Se verificaron 20 comprobaciones complementarias, entre ellas S/ 300.005, monto máximo, valores no finitos, precisión del dinero y reutilización efectiva de la política. Se documentaron las limitaciones y el estado del PR. |

Las consignas de la tabla resumen el trabajo hecho en la misma sesión. El material indica que el borrador se preparó para clase con el prompt ilustrativo «haz la función de reembolso para RutaColca». La segunda lectura se enfocó en líneas, gravedad, riesgos y compuertas del Anexo A. No se lanzó una sesión externa para P1.

## Correcciones y tiempo

- **Correcciones humanas observadas al asistente en esta sesión: 0.** La revisión independiente del equipo y su eventual registro de correcciones quedan pendientes.
- **Ajustes técnicos observados:** se corrigió el etiquetado de los wheels universales al recuperar Radon y se conservó su versión registrada. En el verificador se aisló el reporte y la base de datos de cobertura, se exigió una salida válida de Radon y se registró como incompleta cualquier compuerta cuya herramienta no pudo ejecutarse.
- **Tiempo verificable hasta las comprobaciones complementarias:** aproximadamente 8 minutos, de 20:16 a 20:24. Incluye el intento de instalación y la comprobación de acceso a PyPI en el navegador. Evaluación, documentación final y empaquetado continuaron en la misma sesión. No hubo una medición comparativa sin IA.
- **Fechas Git:** se asignaron fechas de autor del 10 al 12 de diciembre, según lo solicitado. Las fechas de confirmación de Git corresponden al momento real de creación de los commits. Las fechas de autor representan la distribución solicitada.

## Cierre

El PR de la implementación queda preparado con un comentario de solicitud de cambios para el borrador. Para completar la entrega en GitHub, falta el remoto del grupo, abrir el PR y contar con revisión humana. También queda pendiente la salida oficial de pytest, pytest-cov, Ruff y Bandit para acreditar 7/7.
