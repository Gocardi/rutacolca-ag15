# E2 · Revisión del PR de IA · HU-RC-21

**Decisión: solicitar cambios.** La cancelación a las 72 horas cumple el tramo del 100 %, el importe debe redondearse con la regla acordada y el cálculo no puede enviar correo ni ejecutar comandos. El borrador es la reconstrucción didáctica incluida en el AG-15.

## Escenarios añadidos a E1

| N.º | Dado | Cuando | Entonces | Borde |
| --- | --- | --- | --- | --- |
| 4 | Pago de S/ 100.00 | El cliente cancela 24 h antes | S/ 50.00, 50 %, sin derivación | 24 h pertenece al tramo del 50 % |
| 5 | Pago de S/ 0.00 | El cliente cancela 10 h antes | `ValueError` | El monto se valida aunque el porcentaje sea cero |
| 6 | Pago de S/ 300.00 y límite de S/ 300.00 | El cliente cancela 80 h antes | S/ 300.00, 100 %, sin derivación | La derivación exige un exceso estricto |

## Hoja de revisión

D1–D6 corresponden a `borrador_ia/reembolso_v0.py`. D7 corresponde a `tests_ia/test_reembolso_ia.py`. Los fallos de borde, dinero, validación y política se contrastaron con los casos originales de la historia.

| ID | Líneas | Gravedad | Defecto y riesgo | Detección |
| --- | --- | --- | --- | --- |
| D1 | 11, 22–23 | Crítica | La función acepta un correo opcional y lo incorpora a un comando con `shell=True`. La entrada puede alterar la ejecución. El envío de correo además excede el alcance del cálculo. | C3 de estilo con Ruff (`S602`) y C4 de seguridad con Bandit (`B602`), según la salida del enunciado. La revisión determina que incluso un correo enviado de forma segura excedería la historia. |
| D2 | 5–8 | Alta | Importa `reembolsos_peru`, ausente de la lista aprobada. El fallback oculta la ausencia. La lógica puede cambiar según el entorno y la dependencia introduce riesgo de cadena de suministro. | C6 de dependencias aprobadas. La lista local basta para rechazar el import. |
| D3 | 11–20 | Alta | Omite validar monto, horas y motivo. Un importe cero o negativo, horas negativas o un motivo desconocido pueden llegar al cálculo. | C1. Fallan los cinco casos de entradas inválidas. |
| D4 | 21 | Alta | Usa S/ 500 en lugar de la política de S/ 300. Un reembolso de S/ 400 omite la revisión del supervisor. | C1 para el resultado de S/ 400 y C7 para la duplicación de la política. |
| D5 | 14–17 | Alta | Usa `> 72` y a las 72 horas aplica 50 %. Para S/ 120.00 devuelve S/ 60.00 cuando corresponden S/ 120.00. | C1 en el caso de 72 horas exactas. |
| D6 | 8, 20 | Alta | Convierte dinero a `float` y, con el fallback `round`, S/ 60.125 queda en S/ 60.12. El empate debe redondearse a S/ 60.13. | C1 con S/ 120.25 al 50 %. Revisión del tipo y del método de redondeo. |
| D7 | 9–10 | Alta | El test del PR fija 50 % a las 72 horas. Copia el resultado de la implementación y legitima el pago incorrecto. | Contraste humano del oráculo con la historia. C1 revela la discrepancia al exigir 100 %, pero no inspecciona la intención ni las aserciones de `tests_ia/`. |

## Comentario para el PR del borrador

> **Solicitar cambios.** Elimina el envío de correo, el parámetro `correo_cliente` y la ejecución de procesos. Retira `reembolsos_peru` y su fallback. Después, valida las entradas antes de calcular, toma el límite de `politica.LIMITE_AGENTE`, corrige el borde de 72 h y convierte el monto a `Decimal` con `ROUND_HALF_UP`. Deriva a supervisión únicamente si el importe redondeado supera el límite. Corrige el test de 72 h para que espere 100 % y verifica con los casos de la especificación. Las tres pruebas incluidas pasan porque una de ellas exige el mismo resultado equivocado que produce el borrador. Adjunta la salida de la suite y del verificador.

## Resultados y alcance de las compuertas

| Evidencia | Borrador | Implementación |
| --- | --- | --- |
| Casos de `tests/`, ejecución auxiliar con Python estándar | 7 pasan y 8 fallan | 15 pasan |
| Casos de `tests_ia/`, ejecución auxiliar | 3 pasan | Apuntan al borrador por diseño |
| Radon 6.0.1 | Complejidad máxima 6 | Máxima 4 |
| Dependencias y política, verificador local | 0 de 2 | 2 de 2 |
| C1–C4 con herramientas oficiales | Sin ejecución completa en este equipo | Sin ejecución completa en este equipo |

La salida del enunciado registra **2/7** para el borrador, con **94 % de cobertura** y complejidad 6. En este equipo las compuertas 1–4 quedaron pendientes por falta de herramientas. El verificador las marca como fallo de verificación, de modo que sus salidas locales registran 1/7 para el borrador y 3/7 para la implementación. Consultar [las evidencias](evidencias/).

Una cobertura alta indica que el conjunto de pruebas ejecutó gran parte del código. La exactitud de los resultados esperados, el permiso para agregar efectos secundarios y la aprobación de dependencias requieren controles diferentes. El umbral de complejidad mide el tamaño del flujo de decisión y permite un algoritmo breve con un borde equivocado.

## Comparación con la revisión asistida

La columna de revisión por lista del Anexo A documenta el contraste directo del código con la historia. La pasada de Codex fue una segunda lectura estática dentro de esta sesión. La revisión y la aprobación del grupo siguen pendientes.

| Aspecto | Revisión por lista del Anexo A | Pasada asistida |
| --- | --- | --- |
| Hallazgos coincidentes | D1–D7, con líneas y efecto | D1–D7, con evidencia del contrato |
| Matiz añadido | D1 combina seguridad y alcance en un registro | Separó cómo Ruff y Bandit detectan el uso de la shell y por qué una persona debe evaluar el envío de correo como efecto lateral |
| Hipótesis descartadas | C6 comprueba la lista aprobada | La falta de aprobación de `reembolsos_peru` está demostrada. Su existencia pública o un posible comportamiento malicioso quedan sin evidencia |
| Límites de detección | C1 falla en 72 h y C7 señala el límite fijo | La pasada estática no certifica cobertura ni puede acreditar revisión humana independiente |

## Socialización

1. **¿Qué demuestran las tres pruebas?** Que el borrador cumple tres aserciones. La de 72 h expresa el resultado equivocado. Los casos de la especificación exponen ocho fallos.
2. **¿Qué debe detectar una persona?** La prueba con el oráculo equivocado y la incorporación de un correo que la historia no solicita. La suite expone el valor incorrecto y el análisis estático señala el uso de la shell, mientras la persona identifica la expectativa errónea y el efecto lateral ajeno al alcance.
3. **¿Qué indica el 94 %?** Que se ejecutó el 94 % de las líneas que midió la cobertura de la ejecución documentada. Los fallos demuestran que alcanzar esas líneas no verifica por sí mismo los resultados ni la seguridad.
4. **¿Cómo medir el aporte de la IA?** Comparar tareas de dificultad semejante con y sin IA, alternando qué integrante realiza cada modalidad. Medir tiempo total hasta aceptación, número de correcciones, compuertas superadas al primer intento, defectos posteriores y capacidad de explicar el cambio. Incluir el tiempo de revisar y corregir propuestas.

Para exponer el defecto más grave, usar D1. La regla preventiva es mantener el cálculo sin efectos secundarios y prohibir `shell=True` y la interpolación de entradas en comandos.
