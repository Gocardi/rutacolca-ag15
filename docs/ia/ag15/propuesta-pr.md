# Propuesta de PR · HU-RC-21

**Título:** AG-15: implementación del cálculo de reembolsos (HU-RC-21)

**Base:** `main`  
**Rama:** `trabajo/ag15`  
**Reemplaza y responde a:** PR #2 (borrador de la IA, revisado con decisión **Solicitar cambios**)

## Resumen

Se completan los seis escenarios Gherkin en `specs/hu-rc-21/spec.md`, se documenta la revisión del PR del borrador de la IA en `docs/ia/ag15/revision-pr.md` (con comentario formal publicado en #2), se completa `AGENTS.md` y se implementa `rutacolca/reembolso.py` mediante TDD sin efectos secundarios. La función usa `Decimal` con `ROUND_HALF_UP`, valida todas las entradas antes de calcular y consulta `politica.LIMITE_AGENTE` y `politica.MOTIVOS`.

## Evidencia comprobada (oficial)

- **`pytest` (borrador):** `8 failed, 7 passed` en `tests/` y `3 passed` en `tests_ia/`.
- **`calidad/verificar.py borrador_ia.reembolso_v0`:** **2/7 compuertas** (cobertura 94 %, complejidad máxima 6; fallan pruebas, Ruff `S602`, Bandit `B602`, dependencia `reembolsos_peru` y límite escrito a mano).
- **`pytest` (implementación):** **15/15 pruebas aprobadas** (`15 passed`) + 20 comprobaciones adicionales de bordes.
- **`calidad/verificar.py rutacolca.reembolso`:** **7/7 compuertas aprobadas**:
  1. Pruebas de la spec: `15 passed`
  2. Cobertura >= 90 %: `91 %`
  3. Estilo y errores (Ruff): `sin avisos`
  4. Seguridad (Bandit): `sin hallazgos medios o altos`
  5. Complejidad <= 10 (Radon): `máxima 4`
  6. Dependencias aprobadas: `solo stdlib, aprobadas o internas`
  7. Regla de la política: `usa politica.LIMITE_AGENTE`

## Respuesta al PR de la IA (#2)

El comentario formal de revisión del Paso 3 (**Solicitar cambios**) fue publicado directamente en el PR #2 y también está documentado en [docs/ia/ag15/revision-pr.md](revision-pr.md#comentario-publicado-en-el-pr-del-borrador-pr-2).

## Uso de IA y bitácora

El uso de asistentes, los prompts y las correcciones realizadas se detallan en [docs/ia/ag15/bitacora-ia.md](bitacora-ia.md).
