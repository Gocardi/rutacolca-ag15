# AGENTS.md · RutaColca

## Proyecto

Plataforma de reservas de tours al valle del Colca. Python 3.12. Paquete `rutacolca/`.

## Cómo trabajar

1. Lee `specs/hu-rc-21/spec.md`, `rutacolca/politica.py`, las pruebas en `tests/` y el código afectado.
2. Acordar el resultado esperado a partir de la historia. Antes de programar cada tarea, ejecutar la prueba correspondiente y registrar el fallo de la versión que se quiere corregir.
3. Implementar el cambio mínimo que haga pasar la prueba. Ejecutar las pruebas relacionadas, revisar el diff, simplificar con las pruebas en verde y volver a ejecutar la suite.
4. Entregar cambios pequeños con los criterios cubiertos, los comandos y sus resultados. Registrar en la bitácora las propuestas de IA y las correcciones humanas. La aprobación y la fusión requieren revisión del equipo.

## Compuertas obligatorias

Desde la raíz, ejecutar `python -m pytest -q tests` y `python calidad/verificar.py rutacolca.reembolso` antes de proponer el cambio. Exigir 15/15 casos de especificación y 7/7 compuertas en la implementación. La CI usa el mismo verificador. Reportar explícitamente cualquier herramienta o comprobación que no haya podido ejecutarse.

## Prohibido

- Cambiar un resultado esperado para ajustarlo al código. El cliente recibe 100 % con 72 horas exactas y 50 % con 24 horas exactas.
- Usar aritmética binaria para el dinero. Construir el `Decimal` desde una representación decimal y cuantizar a centavos con `ROUND_HALF_UP`.
- Escribir otra vez el límite de supervisión ni el catálogo de motivos. Usar `politica.LIMITE_AGENTE` y `politica.MOTIVOS`. Comparar con el importe redondeado usando `>`.
- Calcular con montos, horas o motivos inválidos. Rechazarlos con `ValueError` antes de aplicar porcentajes.
- Incorporar dependencias externas fuera de `calidad/dependencias_aprobadas.txt` ni ocultarlas detrás de un fallback. Verificar cualquier propuesta de alta antes de instalarla.
- Usar `shell=True`, interpolar entradas en comandos o agregar correo, red, archivos u otros efectos secundarios al cálculo.
- Usar datos reales de clientes, credenciales o claves en código, prompts o evidencias. Usar datos ficticios del caso.
