# Propuesta de PR · HU-RC-21

**Título:** Implementar cálculo de reembolsos de RutaColca con HU-RC-21

**Base:** `main`
**Rama:** `trabajo/ag15`

## Resumen

Se completan los seis escenarios Gherkin, se registra la revisión del PR didáctico y se implementa un cálculo sin efectos secundarios. La función usa `Decimal` con `ROUND_HALF_UP`, valida las entradas antes de calcular y consulta el límite compartido de supervisión. El verificador utiliza almacenamiento temporal aislado para la cobertura y comunica errores de herramientas.

## Evidencia comprobada

- Los 15 casos originales pasan en la ejecución auxiliar.
- La implementación supera las compuertas de complejidad, dependencias y política en el entorno local. Radon reporta complejidad máxima 4.
- Pendientes para CI: las compuertas de pytest, cobertura, Ruff y Bandit.

## Uso de IA y revisión

Codex asistió en la revisión estática, el código, la ejecución local y la documentación. La bitácora especifica qué resultados se verificaron. Solicitar revisión del equipo y comprobar 7/7 en CI antes de fusionar.

El comentario de [revisión del borrador](revision-pr.md#comentario-para-el-pr-del-borrador) contiene la solicitud de cambios. Si el PR original existe en GitHub, el equipo puede enlazarlo en esta propuesta y responder allí con ese comentario.
