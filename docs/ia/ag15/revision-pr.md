# E2 · Revisión del PR de IA · HU-RC-21

**Decisión: solicitar cambios.** La cancelación a las 72 horas cumple el tramo del 100 %, el importe debe redondearse con `Decimal` y `ROUND_HALF_UP`, y el cálculo no puede enviar correo ni ejecutar comandos de shell. El borrador corresponde a la reconstrucción didáctica incluida en el AG-15, publicada en el [PR #2](https://github.com/Gocardi/rutacolca-ag15/pull/2) con el comentario de revisión del equipo y reemplazada por la implementación verificada del [PR #1](https://github.com/Gocardi/rutacolca-ag15/pull/1).

## Organización del grupo

| Rol | Integrante | Evidencia |
| --- | --- | --- |
| Analista de la especificación | Johann Andre Caceres Ruiz | `specs/hu-rc-21/spec.md` (E1) |
| Revisor del PR | Sebastian Alfredo Riveros Valeriano | `docs/ia/ag15/revision-pr.md` y comentario en PR #2 (E2) |
| Responsable de compuertas | Diego Alejandro Carbajal Gonzales | `rutacolca/reembolso.py`, salidas 7/7 y PR #1 (E3) |
| Responsable de `AGENTS.md` y bitácora | Saul Andre Sivincha Machaca | `AGENTS.md` y `docs/ia/ag15/bitacora-ia.md` (E4, E5) |

## Escenarios añadidos a E1

| N.º | Dado | Cuando | Entonces | Borde |
| --- | --- | --- | --- | --- |
| 4 | Pago de S/ 100.00 | El cliente cancela 24 h antes | S/ 50.00, 50 %, sin derivación | 24 h exactas pertenece al tramo del 50 % |
| 5 | Pago de S/ 0.00 | El cliente cancela 10 h antes | `ValueError` | El monto se valida aunque el porcentaje sea cero |
| 6 | Pago de S/ 300.00 y límite de S/ 300.00 | El cliente cancela 80 h antes | S/ 300.00, 100 %, sin derivación | La derivación exige un exceso estricto (`>`) |

## Hoja de revisión

D1–D6 corresponden a `borrador_ia/reembolso_v0.py`. D7 corresponde a `tests_ia/test_reembolso_ia.py`. Todos los defectos se verificaron contra la especificación HU-RC-21 y las salidas oficiales de `pytest` y `calidad/verificar.py`.

| ID | Líneas | Gravedad | Defecto y riesgo | Detección |
| --- | --- | --- | --- | --- |
| D1 | 11, 22–23 | Crítica | La función acepta `correo_cliente` y lo interpola en `subprocess.run(..., shell=True)`. Introduce vulnerabilidad de inyección de comandos y un envío de correo ajeno al alcance de la historia. | C3 Ruff (`S602`) y C4 Bandit (`B602`). La revisión humana detecta además que el envío de correo está fuera de alcance. |
| D2 | 5–8 | Alta | Importa `reembolsos_peru`, ausente de `calidad/dependencias_aprobadas.txt`, y oculta su ausencia con `except ImportError: redondear = round`. Cambia el comportamiento según el entorno y expone a paquetes alucinados (cadena de suministro). | C6 Dependencias aprobadas (`reembolsos_peru`). |
| D3 | 11–20 | Alta | Omite validar monto (`0 < monto <= 10 000`), horas (`>= 0`) y motivo válido (`politica.MOTIVOS`). Permite calcular con entradas inválidas en lugar de lanzar `ValueError`. | C1 Pruebas de la especificación (fallan 5 casos de entradas inválidas). |
| D4 | 21 | Alta | Escribe el límite de supervisión a mano (`monto > 500`) en lugar de consultar `politica.LIMITE_AGENTE` (S/ 300). Un reembolso de S/ 400 evade la supervisión obligatoria. | C1 Pruebas de la especificación y C7 Regla de la política (`límite escrito a mano`). |
| D5 | 14–17 | Alta | Usa `horas_antes > 72` en vez de `>= 72`. A las 72 horas exactas aplica 50 % (S/ 60.00 por S/ 120.00) cuando corresponde 100 % (S/ 120.00). | C1 Pruebas de la especificación (`test_porcentaje_por_anticipacion_del_cliente[72-100]`). |
| D6 | 8, 20 | Alta | Convierte dinero a `float` y con `round` aplica redondeo al par: `120.25 * 50 / 100 = 60.125` se redondea a `60.12` en lugar de `Decimal("60.13")` (`ROUND_HALF_UP`). | C1 Pruebas de la especificación (`test_redondeo_mitad_hacia_arriba`) y revisión de tipo monetario. |
| D7 | 9–10 | Alta | `test_reembolso_medio` exige `porcentaje == 50` a las 72 horas exactas. La prueba copia el defecto del borrador y confirma su propio error. | Contraste humano del oráculo con HU-RC-21 (C1 evidencia la discrepancia funcional, pero no inspecciona `tests_ia/`). |

## Comentario publicado en el PR del borrador (PR #2)

> **Solicitar cambios.** Elimina el envío de correo, el parámetro `correo_cliente` y la ejecución de procesos con `shell=True`. Retira `reembolsos_peru` y su fallback silencioso. Después, valida las entradas antes de calcular (`ValueError`), toma el límite de `politica.LIMITE_AGENTE`, corrige el borde de 72 h (`>= 72`) y convierte el monto a `Decimal` con `ROUND_HALF_UP`. Deriva a supervisión únicamente si el importe redondeado supera el límite. Corrige el test de 72 h para que espere 100 % y verifica con los casos de la especificación. Las tres pruebas incluidas pasan porque una de ellas exige el mismo resultado equivocado que produce el borrador. Adjunta la salida de `pytest` (15/15) y de `calidad/verificar.py` (7/7).

## Resultados y alcance de las compuertas

| Compuerta | Borrador (`borrador_ia.reembolso_v0`) | Implementación (`rutacolca.reembolso`) |
| --- | --- | --- |
| 1. Pruebas de la spec (`pytest`) | **FALLA** (`8 failed, 7 passed`) | **PASA** (`15 passed`) |
| 2. Cobertura >= 90 % (`pytest-cov`) | **PASA** (`94 %`) | **PASA** (`91 %`) |
| 3. Estilo y errores (`ruff`) | **FALLA** (`S602`) | **PASA** (`sin avisos`) |
| 4. Seguridad (`bandit`) | **FALLA** (`B602`) | **PASA** (`sin hallazgos medios o altos`) |
| 5. Complejidad <= 10 (`radon`) | **PASA** (`máxima 6`) | **PASA** (`máxima 4`) |
| 6. Dependencias aprobadas (AST) | **FALLA** (`reembolsos_peru`) | **PASA** (`solo stdlib, aprobadas o internas`) |
| 7. Regla de la política | **FALLA** (`límite escrito a mano`) | **PASA** (`usa politica.LIMITE_AGENTE`) |
| **Resultado total** | **2/7 compuertas** | **7/7 compuertas** |

Adicionalmente, las 3 pruebas del PR del borrador (`tests_ia/test_reembolso_ia.py`) pasan (`3 passed`), mientras que las 20 comprobaciones complementarias en [07-bordes-adicionales.txt](evidencias/07-bordes-adicionales.txt) pasan en la implementación. Consultar todas las salidas en [evidencias/](evidencias/).

**Por qué ninguna compuerta basta sola:** el borrador aprueba cobertura (94 %) y complejidad ciclomática (máxima 6) pese a tener una vulnerabilidad crítica de inyección de comandos, una dependencia no aprobada, un límite inventado y cálculos monetarios incorrectos. La cobertura solo mide líneas ejecutadas, no la validez del oráculo ni la seguridad; la complejidad solo acota ramificaciones, no la corrección de los bordes ni el cumplimiento del alcance.

## Comparación con la revisión asistida (Prompt P1)

| Aspecto | Revisión del equipo (Anexo A) | Segunda revisión asistida por IA (P1) |
| --- | --- | --- |
| Defectos encontrados | D1–D7, con línea, riesgo y compuerta | D1–D7, priorizando gravedad de seguridad y negocio |
| Matices aportados | Agrupó en D1 el riesgo técnico y la violación de alcance; detectó la aserción defectuosa en `tests_ia/` contra la historia | Distinguió con precisión qué captura el análisis estático (`S602`/`B602`) frente a lo que requiere juicio de alcance (correo no solicitado) |
| Falsos positivos / afirmaciones sin evidencia | Ninguno | Se descartó asumir sin prueba si `reembolsos_peru` existe o es malicioso en PyPI; lo verificable es que no está aprobado en C6 |
| Omisiones / límites | Ninguna en D1–D7 tras contrastar con `pytest` y `verificar.py` | La revisión estática por sí sola no mide cobertura ni sustituye la ejecución real de compuertas ni la aprobación humana |

## Socialización

1. **¿Por qué las 3 pruebas del PR no demuestran que el código cumple la historia?** Porque omiten casos de validación, redondeo y política, y además `test_reembolso_medio` afirma 50 % a las 72 horas exactas (confirmando el error del borrador). Las pruebas derivadas de la especificación exponen 8 fallos.
2. **¿Qué defecto no habría detectado ninguna compuerta automática y solo una persona?** Que la función agregue un envío de correo fuera del alcance de HU-RC-21 (las compuertas detectan `shell=True`, pero aprobarían un envío de correo implementado de forma segura) y que una prueba escrita por la IA tenga un oráculo incorrecto (`tests_ia/`).
3. **La cobertura del borrador es 94 %. ¿Qué dice eso de la cobertura como medida de calidad?** Que la cobertura solo indica qué porcentaje de líneas se ejecutaron durante las pruebas, no si el código cumple la especificación, maneja dinero correctamente o es seguro.
4. **¿Qué medirían para saber si la IA realmente acelera a su equipo?** Comparar tareas equivalentes con y sin IA midiendo tiempo total hasta fusión (incluyendo revisión y corrección), número de defectos escapados a revisión/producción, tasa de compuertas aprobadas al primer intento y comprensión del código por parte del equipo.

Para la socialización en clase, el defecto más grave es **D1** (inyección de comandos vía `shell=True` + efecto secundario de correo no solicitado) y la regla preventiva de `AGENTS.md` es prohibir `shell=True`, la interpolación de entradas en comandos y cualquier efecto secundario ajeno al alcance de la historia.
