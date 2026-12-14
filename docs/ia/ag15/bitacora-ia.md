# E5 · Bitácora de IA · HU-RC-21

**Fecha de ejecución:** 13 de diciembre de 2026 (hora de Lima).  
**Asistentes utilizados:** Codex en modo agente (sesión inicial) y Antigravity/Gemini en modo agente (verificación completa de compuertas, PRs y reporte final).  
**Datos:** datos ficticios del caso práctico RutaColca (sin credenciales ni datos personales).

## Integrantes y roles

| Integrante | Rol |
| --- | --- |
| Johann Andre Caceres Ruiz | Analista de la especificación (E1) |
| Sebastian Alfredo Riveros Valeriano | Revisor del PR (E2) |
| Diego Alejandro Carbajal Gonzales | Responsable de compuertas y repositorio GitHub (E3) |
| Saul Andre Sivincha Machaca | Responsable de `AGENTS.md` y bitácora (E4, E5) |

## Prompts, tareas y resultados

| Etapa | Prompt / consigna de trabajo | Resultado registrado |
| --- | --- | --- |
| 1. Especificación y revisión estática (20:16–20:18) | Revisar `specs/hu-rc-21/spec.md`, `borrador_ia/reembolso_v0.py` y `tests_ia/test_reembolso_ia.py` línea por línea con la lista del Anexo A antes de programar. | Se añadieron los escenarios 4–6 en `spec.md`, se redactó `AGENTS.md` y se documentaron los 7 defectos (D1–D7) con línea, gravedad y compuerta. |
| 2. Implementación con TDD (20:18–20:20) | Implementar `rutacolca/reembolso.py` tarea por tarea usando `tests/test_reembolso.py` como oráculo (porcentajes → redondeo decimal → validación → política de supervisión). | En rojo: 8 fallan y 7 pasan en el borrador. En verde: 15/15 casos de la especificación y 20 comprobaciones complementarias en `rutacolca/reembolso.py`. |
| 3. Intento inicial de compuertas (20:20–20:24) | Ejecutar `calidad/verificar.py` y adaptar compatibilidad multiplataforma (Windows/Linux) aislando archivos temporales de cobertura. | Se mejoró `calidad/verificar.py`, pero en la sesión inicial solo estuvo disponible `radon` (quedando 1/7 y 3/7 incompletos en esa corrida). |
| 4. Verificación completa 7/7 y PRs en GitHub (22:45–22:55) | Instalar las dependencias oficiales (`pytest`, `pytest-cov`, `ruff`, `bandit`, `radon`), volver a ejecutar las 7 compuertas, publicar ambos PRs en `Gocardi/rutacolca-ag15`, dejar el comentario de revisión del Paso 3 en el PR del borrador y actualizar evidencias e informe formal. | **Borrador:** `8 failed, 7 passed` y **2/7 compuertas** (94 % cobertura, Ruff `S602`, Bandit `B602`, complejidad 6, `reembolsos_peru`, límite a mano). **Implementación:** `15 passed` y **7/7 compuertas** (91 % cobertura, sin avisos, sin hallazgos medios/altos, complejidad máxima 4, dependencias aprobadas, `politica.LIMITE_AGENTE`). Se publicaron PR #2 (borrador IA con comentario `Solicitar cambios`) y PR #1 (implementación verificada del grupo). |

## Correcciones al asistente y aprendizajes

- **Correcciones realizadas al trabajo asistido (3 intervenciones):**
  1. **Evidencias incompletas (3/7 → 7/7):** la primera sesión dejó documentadas salidas con un ejecutor auxiliar y 4 compuertas marcadas como pendientes por falta de instalación de `pytest`, `pytest-cov`, `ruff` y `bandit`. Se corrigió instalando el conjunto oficial de herramientas en `.ag15-venv`, ejecutando `pytest` y `calidad/verificar.py` de forma real y regenerando las evidencias `01`–`06` en UTF-8 limpio (eliminando también caracteres corruptos de consola Windows).
  2. **Flujo de Pull Requests en GitHub:** la rama `pr/ia-borrador` apuntaba al mismo commit que `main` y nunca se había subido ni abierto el PR del borrador de la IA. Se creó el commit didáctico del borrador en `pr/ia-borrador`, se abrió el [PR #2](https://github.com/Gocardi/rutacolca-ag15/pull/2), se publicó la revisión formal (`Solicitar cambios`) y se vinculó con el [PR #1](https://github.com/Gocardi/rutacolca-ag15/pull/1) de la implementación del equipo.
  3. **Trazabilidad del informe:** se actualizaron `revision-pr.md`, `propuesta-pr.md`, `README.md`, la bitácora y el informe PDF formal para reflejar los resultados oficiales 7/7, los integrantes del grupo y las capturas reales de los Pull Requests en GitHub.
- **Tiempo invertido:** ~25 minutos en total (8 minutos de análisis e implementación TDD inicial + ~17 minutos de verificación oficial de las 7 compuertas, publicación/revisión de PRs, capturas y cierre del informe formal).

## Cierre

Todos los entregables E1–E5 están completos, verificados con las herramientas oficiales (`15/15` pruebas y `7/7` compuertas) y publicados en el repositorio `https://github.com/Gocardi/rutacolca-ag15` con el PR #2 del borrador revisado (`Solicitar cambios`) y el PR #1 de la implementación listo para aprobación y fusión.
